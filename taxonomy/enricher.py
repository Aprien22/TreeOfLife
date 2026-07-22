import requests, re

class Enricher:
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