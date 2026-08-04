# taxonomy/statistics.py
from taxonomy.taxon import Taxon
from taxonomy.taxonomy import Taxonomy
from typing import List, Dict, Tuple

# --- Basic Counts ---
def count_total_taxa(root: Taxon) -> int:
    total_taxa = 1

    for child in root.children:
        total_taxa += count_total_taxa(child)

    return total_taxa

def count_by_rank(root: Taxon) -> Dict[str, int]:
    rank_counts: Dict[str, int] = {}

    rank_counts[root.rank] = rank_counts.get(root.rank, 0) + 1
    
    for child in root.children:
        child_counts = count_by_rank(child)

        for (rank, count) in child_counts.items():
            rank_counts[rank] = rank_counts.get(rank, 0) + count
    
    return rank_counts

def count_extinct_by_rank(root: Taxon) -> Dict[str, int]: 
    rank_counts: Dict[str, int] = {}

    if root.extinct:
        rank_counts[root.rank] = rank_counts.get(root.rank, 0) + 1
    
    for child in root.children:        
        child_counts = count_extinct_by_rank(child)

        for (rank, count) in child_counts.items():
            rank_counts[rank] = rank_counts.get(rank, 0) + count
    
    return rank_counts

# --- Structural Analysis ---
def get_max_depth(root: Taxon) -> int:
    if root is None:
        return 0
    
    if not root.children:
        return 1
    
    max_depth = 0

    for child in root.children:
        child_depth = get_max_depth(child)

        if max_depth < child_depth:
            max_depth = child_depth

    return max_depth + 1


def get_leaves_count(root: Taxon) -> int: 
    if root is None:
        return 0

    if not root.children:
        return 1

    count = 0
    for child in root.children:
        count += get_leaves_count(child)

    return count

def count_internal_taxa(root: Taxon) -> int: 
    if root is None:
        return 0

    if not root.children:
        return 0

    count = 1
    for child in root.children:
        count += count_internal_taxa(child)

    return count

def get_average_branching_factor(root: Taxon) -> float:
    total_taxa = count_total_taxa(root)
    internal_nodes = count_internal_taxa(root)

    if internal_nodes == 0:
        return 0
    
    return (total_taxa - 1) / internal_nodes

# --- Path Analysis ---
def get_deepest_lineage(root: Taxon) -> List[Taxon]:
    if root is None:
        return []
    
    if not root.children:
        return [root]
    
    deepest_lineage = []

    for child in root.children:
        lineage = get_deepest_lineage(child)

        if len(deepest_lineage) < len(lineage):
            deepest_lineage = lineage

    return [root] + deepest_lineage

def get_average_lineage_length(root: Taxon) -> float:
    if root is None:
        return 0
    
    total_length, total_leaves = _sum_lineage_length(root, 1)

    return total_length / total_leaves

def _sum_lineage_length(root: Taxon, depth: int) -> int:
    if root is None:
        return (0, 0)
    
    if not root.children:
        return (depth, 1)
    
    total_length = 0
    total_leaves = 0

    for child in root.children:
        length_count, leaves_count = _sum_lineage_length(child, depth + 1)

        total_length = total_length + length_count
        total_leaves = total_leaves+ leaves_count

    return (total_length, total_leaves)

    