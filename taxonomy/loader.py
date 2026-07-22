import csv
import json
from pathlib import Path
from typing import Dict, List

from taxonomy.taxon import Taxon
from taxonomy.taxonomy import Taxonomy
from environment.environment import Habitat
from environment.environment import GeographicRegion
from taxonomy.taxonomic_node import TaxonomicNode
from taxonomy.relationship import Relationship
from taxonomy.relationship_type import RelationshipType
from taxonomy.relationships import connect


def _resolve_path(file_path: str) -> Path:
    """Helper to resolve a path across common working directories."""
    path = Path(file_path)
    search_paths = [path]

    if not path.is_absolute():
        project_root = Path(__file__).resolve().parents[1]
        search_paths.append(Path.cwd() / path)
        search_paths.append(project_root / path)
        search_paths.append(project_root / "data" / path.name)

        if str(path).startswith("tree_of_life_project/"):
            stripped_path = Path(str(path).removeprefix("tree_of_life_project/"))
            search_paths.append(Path.cwd() / stripped_path)
            search_paths.append(project_root / stripped_path)
            search_paths.append(project_root / "data" / stripped_path.name)

    for candidate in search_paths:
        if candidate.exists():
            return candidate

    raise FileNotFoundError(f"Could not find file: {file_path}")


def load_taxonomy(file_path: str) -> Taxonomy:
    """Load a taxonomy tree from a JSON file and return it as a Taxonomy object."""
    resolved = _resolve_path(file_path)
    with open(resolved, "r", encoding="utf-8") as file:
        data = json.load(file)
    return Taxonomy(build_taxonomy(data))


def build_taxonomy(data: dict) -> Taxon:
    """Recursively build a Taxon tree from a nested dictionary structure."""
    taxon = Taxon(
                    scientific_name=data["scientific_name"],
                    common_name=data.get("common_name", ""),
                    rank=data.get("rank", ""),
                    rank_order=int(data.get("rank_order", 0)),
                    description=data.get("description", ""),
                    extinct=data.get("extinct", False),
                    synonyms=data.get("synonyms", []),
                )

    # Build every child recursively and attach it to the current node.
    for child in data.get("children", []):
        child_taxon = build_taxonomy(child)
        taxon.add_child(child_taxon)

    return taxon

def load_habitats(file_path: str) -> Dict[str, Habitat]:
    """Load habitats from a JSON file and return them mapped by lowercase name."""
    resolved = _resolve_path(file_path)
    with open(resolved, "r", encoding="utf-8") as file:
        data = json.load(file)

    habitats = {}
    for item in data:
        habitat = Habitat(
                            habitat_name=item["name"],
                            biome=item.get("biome", ""),
                            description=item.get("description", "")
                        )
        habitats[habitat.name.lower()] = habitat
    return habitats

def load_geograhpic_region(file_path: str) -> Dict[str, Habitat]:
    """Load geographic regions from a JSON file and return them mapped by lowercase name."""
    resolved = _resolve_path(file_path)
    with open(resolved, "r", encoding="utf-8") as file:
        data = json.load(file)

    geographic_regions = {}
    for item in data:
        geographic_region = GeographicRegion(
                            country_name=item["name"],
                            continent=item["continent"],
                            country_code=item.get("country_code", ""),
                            description=item.get("description", "")
                        )
        geographic_regions[geographic_region.name.lower()] = geographic_region
    return geographic_regions

def load_relationships( file_path: str, nodes: Dict[str, TaxonomicNode]) -> List[Relationship]:
    """
    Load relationships from a CSV file and connect nodes in the lookup.
    
    The CSV file should have headers: source,target,relationship,description
    """
    resolved = _resolve_path(file_path)
    relationships = []
    with open(resolved, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            src_name = row["source"].strip()
            tgt_name = row["target"].strip()
            rel_type_str = row["relationship"].strip()
            description = row.get("description", "").strip() or None

            src_node = nodes.get(src_name.lower())
            tgt_node = nodes.get(tgt_name.lower())

            if not src_node:
                print(f"Warning: Source node '{src_name}' not found. Skipping relationship.")
                continue
            if not tgt_node:
                print(f"Warning: Target node '{tgt_name}' not found. Skipping relationship.")
                continue

            try:
                rel_type = RelationshipType[rel_type_str]
            except KeyError:
                print(f"Warning: Invalid relationship type '{rel_type_str}'. Skipping.")
                continue

            rel = connect(src_node, tgt_node, rel_type, description)
            relationships.append(rel)

    return relationships
