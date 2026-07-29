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

    def fetch_subtree(self, root_api_id, repository: Repository) -> None:
        queue = deque([(root_api_id, 0)])
        visited = set()

        while queue:
            current_id, depth = queue.popleft()
            is_root = (current_id == root_api_id)

            if current_id in visited:
                continue

            visited.add(current_id)
            
            if self.depth_limit is not None and depth > self.depth_limit:
                continue 

            record = self.fetch_taxon(current_id)

            if not self.should_import(record):
                continue

            taxon = self.map_record_to_taxon(record)
            if current_id == root_api_id:
                taxon.parent_id = None
            self.enrich_taxon(taxon, record)


            repository.insert_taxon(taxon)


            time.sleep(self.rate_limit)

            children_ids = self.fetch_children_ids(current_id)
            for child_id in children_ids:
                queue.append((child_id, depth + 1))


    def load(self, root_api_id: str, repository: Repository):
        print("Clearing current table...")
        repository.clear_table()

        print("Fetching taxa from API...")
        self.fetch_subtree(root_api_id, repository)

        print("Saving to Database...")

        print("Done!")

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

    @abstractmethod
    def should_import(self, record: dict) -> bool:
        """Return True if this record should be imported."""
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
        parent = self.get_parent_id(record)
        rank = record.get("rank", "").upper()

        return Taxon(
            api_id                  = str(record["key"]),
            parent_id               = parent,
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
    
    def should_import(self, record: dict) -> bool:
        VALID_RANKS = set(RANK_ORDER_MAP.keys()) - {"ROOT"}
        
        if record.get("taxonomicStatus") != "ACCEPTED":
            return False 
        
        rank = record.get("rank", "").upper()
        if rank not in VALID_RANKS:
            return False 
        
        return True
    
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