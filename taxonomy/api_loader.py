from abc import ABC, abstractmethod
from collections import deque
from taxonomy.taxon import Taxon
from taxonomy.repository import Repository

import requests, re
import time

class APILoader(ABC):
    def __init__(self, rate_limit: float = 0.2, depth_limit: int | None = None):
        self.rate_limit = rate_limit
        self.depth_limit = depth_limit

    def fetch_subtree(self, root_api_id) -> tuple[dict, dict]:
        taxon_map = {}
        parent_map = {}
        depth_map = {}

        queue = deque([(root_api_id, 0)])

        while queue:
            current_id, depth = queue.popleft()

            if current_id in taxon_map:
                continue

            if self.depth_limit is not None and depth > self.depth_limit:
                continue 

            record = self.fetch_taxon(current_id)
            taxon = self.map_record_to_taxon(record)
            self.enrich_taxon(taxon, record)

            taxon_map[current_id] = taxon
            parent_key = self.get_parent_id(record)
            parent_map[current_id] = str(parent_key) if parent_key is not None else None
            depth_map[current_id] = depth

            time.sleep(self.rate_limit)

            children_ids = self.fetch_children_ids(current_id)
            for child_id in children_ids:
                queue.append((child_id, depth + 1))

        return taxon_map, parent_map

    def link_tree(self, taxon_map: dict, parent_map: dict) -> Taxon | None:
        root = None

        for api_id, taxon in taxon_map.items():
            parent_api_id = parent_map.get(api_id)

            if parent_api_id is None or parent_api_id not in taxon_map:
                root = taxon
                continue

            parent_taxon = taxon_map[parent_api_id]
            parent_taxon.add_child(taxon)

        return root

    def load(self, root_api_id: str, repository: Repository) -> Taxon | None:
        print("Fetching taxa from API...")
        taxon_map, parent_map = self.fetch_subtree(root_api_id)
        print(f"Fetched {len(taxon_map)} taxa.")

        print("Linking Tree in Memory...")
        root = self.link_tree(taxon_map, parent_map)

        print("Saving to Database...")
        repository.clear_table()
        repository.insert_taxon_tree(root)


        print("Done!")
        # print(f"Done. Total Saved {repository.count()}") # Add count method in repository.
        return root

    @abstractmethod
    def fetch_taxon(self, api_id: str) -> dict:
        pass

    @abstractmethod
    def fetch_children_ids(self, api_id: str) -> list[str]:
        pass

    @abstractmethod
    def map_record_to_taxon(self, record: dict) -> Taxon:
        pass

    @abstractmethod
    def get_parent_id(self, record: dict) -> str | None:
        pass

    @abstractmethod
    def enrich_taxon(self, taxon: Taxon, record: dict) -> None:
        """ Populate additional information on an already-created Taxon."""
        pass

RANK_ORDER_MAP = {
    "ROOT": -1,
    "DOMAIN": 0,
    "SUPERKINGDOM": 0,
    "KINGDOM": 1,
    "SUBKINGDOM": 2,
    "PHYLUM": 3,
    "SUBPHYLUM": 4,
    "CLASS": 5,
    "SUBCLASS": 6,
    "INFRACLASS": 7,
    "ORDER": 8,
    "SUBORDER": 9,
    "INFRAORDER": 10,
    "FAMILY": 11,
    "SUBFAMILY": 12,
    "TRIBE": 13,
    "SUBTRIBE": 14,
    "GENUS": 15,
    "SUBGENUS": 16,
    "SPECIES": 17,
    "SUBSPECIES": 18,
    "VARIETY": 19,
    "FORM": 20,
}
class GBIFLoader(APILoader):

    BASE_URL = "https://api.gbif.org/v1/species"

    def fetch_taxon(self, api_id: str) -> dict:
        response = requests.get(f"{self.BASE_URL}/{api_id}", timeout=10)
        response.raise_for_status()
        return response.json()

    def fetch_children_ids(self, api_id) -> list[str]:
        ids = []
        offset = 0
        limit = 100

        while True:
            response = requests.get(f"{self.BASE_URL}/{api_id}/children", params={"offset": offset, "limit": limit}, timeout=10)
            response.raise_for_status()
            data = response.json()

            for result in data.get("results", []):
                ids.append(str(result["key"]))

            if data.get("endOfRecords", True):
                break

            offset += limit
            time.sleep(self.rate_limit)

        return ids
        
    def map_record_to_taxon(self, record: dict) -> Taxon | None:
        rank = record.get("rank", "").upper()

        return Taxon(
            api_id                  = str(record["key"]),
            scientific_name         = record.get("canonicalName", ""),
            common_name             = record.get("vernacularName", ""),
            rank                    = rank.capitalize(),
            rank_order              = RANK_ORDER_MAP.get(rank, 0),
            description             = "",
            extinct                 = record.get("extinct", False),
        )
    
    def get_parent_id(self, record: dict) -> str | None:
        parent_key = record.get("parentKey")
        return str(parent_key) if parent_key is not None else None
    
    def enrich_taxon(self, taxon: Taxon, record: dict):
        usage_key = record["key"]

        taxon.description = self.get_description(usage_key)

        synonyms = self.get_synonyms(usage_key)
        taxon.synonyms.extend(synonyms)

        if not taxon.common_name:
            taxon.common_name = self.get_common_name(usage_key)

    def get_description(self, usage_key):
        url = f"https://api.gbif.org/v1/species/{usage_key}/descriptions"

        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return ""
        
        results = response.json().get("results", [])
        for item in results:
            lang = item.get("language")
            if lang in ("eng", "en"):
                desc = item.get("description")
                if desc:
                    return self.clean_html(desc)
       
        return ""
    
    def get_synonyms(self, usage_key):
        url = f"https://api.gbif.org/v1/species/{usage_key}/synonyms"

        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            results = response.json().get("results", [])
            return list(set(item["scientificName"] for item in results if "scientificName" in item))
        return ""
    
    def get_common_name(self, usage_key):
        url = f"https://api.gbif.org/v1/species/{usage_key}/vernacularNames"

        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            results = response.json().get("results", [])
            for item in results:
                if item.get("language") == "eng":
                    return item.get("vernacularName")
        return ""


    @staticmethod
    def clean_html(text):
        """Utility to strip HTML tags from descriptions."""
        if not text: return ""
        return re.sub('<[^<]+?>', '', text).strip()