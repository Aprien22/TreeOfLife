"""
Functions for printing taxonomy trees.

This module provides functions for displaying a taxonomy tree in a
hierarchical manner.
"""

from taxonomy.taxon import Taxon
from taxonomy.taxonomic_node import TaxonomicNode
from typing import List, Dict


def _print_child(current_taxon: Taxon, prefix: str, is_last: bool) -> None:
    """
    Recursively print a taxon's descendants.

    Parameters:
        current_taxon (Taxon): The current taxon being displayed.
        prefix (str): The indentation prefix for the current level.
        is_last (bool): True if this is the last child of its parent.
    """
    connector = "└── " if is_last else "├── "
    print(f"{prefix}{connector}{current_taxon.scientific_name}")

    new_prefix = prefix + ("    " if is_last else "│   ")

    for index, child in enumerate(current_taxon.children):
        child_is_last = index == len(current_taxon.children) - 1
        _print_child(child, new_prefix, child_is_last)


def print_tree(root: Taxon) -> None:
    """
    Display a taxonomy tree starting from the given root taxon.

    Parameters:
        root (Taxon): The root of the tree to display.
    """
    print(root.scientific_name)

    for index, child in enumerate(root.children):
        child_is_last = index == len(root.children) - 1
        _print_child(child, "", child_is_last)

    print()


def print_lineage(ancestors: list[Taxon]) -> None:
    """
    Display the lineage from the highest ancestor to the given taxon.

    Parameters:
        ancestors (list[Taxon]): A lineage returned by get_ancestors().
    """
    if not ancestors:
        return

    for index, taxon in enumerate(ancestors):
        if index == 0:
            print(taxon.scientific_name)
        else:
            indent = "    " * (index - 1)
            print(f"{indent}└── {taxon.scientific_name}")


def print_list_results(taxon_list: List[Taxon]) -> None:
    if not taxon_list:
        return

    for child in taxon_list:
        print(f"- {child.scientific_name}")


def print_by_rank_statistics(taxon_dict: Dict[str, int]) -> None:
    for (rank, count) in taxon_dict.items():
        print(f"{rank}: {count}")

    print("")


def print_relationships(node: TaxonomicNode) -> None:
    """Prints all outgoing relationships for any TaxonomicNode (Taxon or Habitat)."""
    if not node.relationships:
        print(f"{node.name} has no biological relationships recorded.")
        return

    print(f"--- Relationships for {node.name} ---")
    for rel in node.relationships:
        print(f"{rel.source.name} → {rel.relationship_type.name} → {rel.target.name}")
        print("-" * 20)