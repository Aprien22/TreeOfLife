import json, time, requests, re
from pathlib import Path

RANK_ORDER = {
    "Domain": 0,
    "Kingdom": 1,
    "Phylum": 2,
    "Class": 3,
    "Order": 4,
    "Family": 5,
    "Genus": 6,
    "Species": 7,
}

def clean_html(text):
    """Utility to strip HTML tags from descriptions."""
    if not text: return ""
    return re.sub('<[^<]+?>', '', text).strip()


def get_gbif_key(scientific_name):
    """Retrieve usageKey from GBIF."""
    url = "https://api.gbif.org/v1/species/match"

    response = requests.get(url, params={"name": scientific_name}, timeout=10)

    if response.status_code == 200:
        data = response.json()
        if data.get("matchType") != "NONE":
            return data.get("usageKey")
    return None

def get_common_name(usage_key):
    url = f"https://api.gbif.org/v1/species/{usage_key}/vernacularNames"

    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        results = response.json().get("results", [])
        for item in results:
            if item.get("language") == "eng":
                return item.get("vernacularName")
    return ""

def get_description(usage_key):
    url = f"https://api.gbif.org/v1/species/{usage_key}/descriptions"

    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        results = response.json().get("results", [])
        for item in results:
            if item.get("language") in ("eng", "en") or not item.get("language"):
                desc = item.get("description")
                if desc:
                    return clean_html(desc)
    return ""

def get_synonyms(usage_key):
    url = f"https://api.gbif.org/v1/species/{usage_key}/synonyms"

    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        results = response.json().get("results", [])
        return list(set(item["scientificName"] for item in results if "scientificName" in item))
    return ""

def enrich_tree(node):
    name = node["scientific_name"]
    print(f"Checking: {name}...")

    usage_key = node.get("gbif_key")
    
    if usage_key is None:
        usage_key = get_gbif_key(name)

        if usage_key is None:
            print(f"Could not Find GBIF key for {name}")
        else:
            node["gbif_key"] = usage_key
    
    print(f"Using GBIF key {usage_key} for {name}")

    if usage_key:
        if not node.get("common_name"):
            node["common_name"] = get_common_name(usage_key)
            print(f"--> Found common name: {node['common_name']}") 
        
        if not node.get("description"):
            node["description"] = get_description(usage_key)
            print(f"--> Found description: {node['description'][:50]}...") 
        
        if not node.get("synonyms"):
            node["synonyms"] = get_synonyms(usage_key)
            print(f"--> Found synonyms: {node['synonyms']}") 

        time.sleep(0.2)

    for child in node.get("children", []):
        enrich_tree(child)


def main():
    direct_path = Path(__file__).resolve().parent
    input_path = direct_path.parent/"data"/"taxonomy.json"
    output_path = direct_path.parent/"data"/"enrich_taxonomy.json"

    print("Loading Old Taxonomy File...")
    with open(input_path, "r", encoding="utf-8") as file:
        taxonomy_data = json.load(file)

    print("Enriching Data...")
    enrich_tree(taxonomy_data)

    print(f"Saving New Data to {output_path}...")
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(taxonomy_data, file, indent=4, ensure_ascii=False)

    print("Enriching Completed")

if __name__ == "__main__":
    main()
