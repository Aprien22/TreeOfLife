from typing import List, Optional

from .taxon import Taxon
from .repository import Repository
from typing import List, Dict, Tuple
from collections import Counter

class Taxonomy:
    """Represents a complete taxonomy tree rooted at a single taxon."""

    def __init__(self, repository: Repository):
        """Store the root taxon for the tree."""
        self.repository = repository
        self.root = repository.get_taxonomy_tree()


    # --- SEARCH QUERIES ----
    def search_taxon(self, target_taxon: str) -> Optional[Taxon]:
        """Search the tree for a taxon whose scientific name matches the target."""
        if self.root is None:
            return None

        target = target_taxon.lower()
        if (target in self.root.scientific_name.lower() or target in self.root.common_name.lower()):
                return self.root

        return self._search_taxon(self.root, target)

    def _search_taxon(self, current_taxon: Taxon, target_taxon: str) -> Optional[Taxon]:
        """Recursively search through the children of the current taxon."""
        for child in current_taxon.children:
            if (target_taxon in child.scientific_name.lower() or target_taxon in child.common_name.lower()):
                 return child
             
             
            result = self._search_taxon(child, target_taxon)
            if result:
                return result

        return None

    # --- FILTER QUERIES ----
    def filter_by_rank(self, rank: str) -> List[Taxon]:
        """Return all taxa in the tree whose rank matches the provided value."""
        if self.root is None:
            return []

        return self._filter_rank_recursive(self.root, rank)

    def _filter_rank_recursive(self, current_taxon: Taxon, rank: str) -> Optional[Taxon]:
        """Recursively collect taxa with a matching rank."""
        filtered_list: List[Taxon] = []

        if current_taxon.rank.lower() == rank.lower():
            filtered_list.append(current_taxon)

        for child in current_taxon.children:
            filtered_list.extend(self._filter_rank_recursive(child, rank))

        return filtered_list

    def filter_by_extinction(self, extinct: bool = True) -> List[Taxon]:
        """Return taxa whose extinction status matches the requested value."""
        if self.root is None:
            return []

        return self._filter_extinction_recursive(self.root, extinct)

    def _filter_extinction_recursive(self, current_taxon: Taxon, extinct: bool = True) -> Optional[Taxon]:
        """Recursively collect taxa by extinction status."""
        filtered_taxon_list: list[Taxon] = []

        if current_taxon.extinct == extinct:
            filtered_taxon_list.append(current_taxon)

        for child in current_taxon.children:
            filtered_taxon_list.extend(self._filter_extinction_recursive(child, extinct))

        return filtered_taxon_list

    def count_taxa_by_rank(self, rank: str) -> int:
        """Count how many taxa in the tree match the requested rank."""
        return len(self.filter_by_rank(rank))

    def count_descendants(self, current_taxon: Taxon) -> int:
        """Count all descendants of the provided taxon, including itself."""
        total = 1
        for child in current_taxon.children:
            total += self.count_descendants(child)

        return total

    def get_descendants(self, taxon: Taxon) -> List[Taxon]:
        """Return a list containing the taxon and all of its descendants."""
        descendants_list: List[Taxon] = [taxon]

        for child in taxon.children:
            descendants_list.extend(self.get_descendants(child))

        return descendants_list

    def get_ancestors(self, taxon: Taxon) -> List[Taxon]:
        """Return the lineage from the root to the given taxon."""
        ancestors_list = []
        current_taxon = taxon

        while current_taxon is not None:
            ancestors_list.append(current_taxon)
            current_taxon = current_taxon.parent

        return list(reversed(ancestors_list))

    def get_last_common_ancestor(self, first_taxon: Taxon, second_taxon: Taxon) -> Taxon | None:
        """Return the lowest shared ancestor of two taxa, if one exists."""
        if first_taxon is None or second_taxon is None:
            return None

        first_lineage = set()
        current = first_taxon

        while current is not None:
            first_lineage.add(current)
            current = current.parent

        current = second_taxon
        while current is not None:
            if current in first_lineage:
                return current
            current = current.parent

        return None

    def is_siblings(self, first_taxon: Taxon, second_taxon: Taxon) -> bool:
        """Return True if two taxa share the same parent."""
        if first_taxon is None or second_taxon is None:
            return False

        return first_taxon.parent == second_taxon.parent

    def is_ancestor(self, taxon: Taxon, target_taxon: Taxon) -> bool:
        """Return True if the first taxon is an ancestor of the second taxon."""
        if taxon is None or target_taxon is None:
            return False

        if taxon.rank_order > target_taxon.rank_order:
            return False

        current = target_taxon
        while current is not None:
            if current == taxon:
                return True
            current = current.parent

        return False


    # --- STATISTICS ----
    def count_total_taxa(self) -> int:
        return self._count_total_taxa(self.root)

    def _count_total_taxa(self, root: Taxon) -> int:
        total_taxa = 1

        for child in root.children:
            total_taxa += self._count_total_taxa(child)

        return total_taxa

    def count_by_rank(self) -> Dict[str, int]:
        rank_counts: Dict[str, int] = {}
        self._count_by_rank(self.root, rank_counts)
        return rank_counts

    def _count_by_rank(self, root: Taxon, rank_counts: Dict[str, int]) -> None:
        rank_counts[root.rank] = rank_counts.get(root.rank, 0) + 1

        for child in root.children:
            self._count_by_rank(child, rank_counts)


    def count_extinct_by_rank(self) -> Dict[str, int]:
        rank_counts: Dict[str, int] = {}
        self._count_extinct_by_rank(self.root, rank_counts)
        return rank_counts

    def _count_extinct_by_rank(self, root: Taxon, rank_counts: Dict[str, int]) -> None: 
        if root.extinct:
            rank_counts[root.rank] = rank_counts.get(root.rank, 0) + 1

        for child in root.children:        
            self._count_extinct_by_rank(child, rank_counts)


    def get_max_depth(self) -> int:
        return self._get_max_depth(self.root)

    def _get_max_depth(self, root: Taxon) -> int:
        if root is None:
            return 0
        
        if not root.children:
            return 1
        
        max_depth = 0

        for child in root.children:
            child_depth = self._get_max_depth(child)

            if max_depth < child_depth:
                max_depth = child_depth

        return max_depth + 1

    def get_leaves_count(self) -> int:
        return self._get_leaves_count(self.root)


    def _get_leaves_count(self, root: Taxon) -> int: 
        if root is None:
            return 0

        if not root.children:
            return 1

        count = 0
        for child in root.children:
            count += self._get_leaves_count(child)

        return count


    def count_internal_taxa(self) -> int: 
        return self._count_internal_taxa(self.root)

    def _count_internal_taxa(self, root: Taxon) -> int: 
        if root is None:
            return 0

        if not root.children:
            return 0

        count = 1
        for child in root.children:
            count += self._count_internal_taxa(child)

        return count

    def get_average_branching_factor(self) -> float:
        return self._get_average_branching_factor(self.root)

    def _get_average_branching_factor(self, root: Taxon) -> float:
        total_taxa = self._count_total_taxa(root)
        internal_nodes = self._count_internal_taxa(root)

        if internal_nodes == 0:
            return 0
        
        return (total_taxa - 1) / internal_nodes

    def get_deepest_lineage(self) -> List[Taxon]:
        return self._get_deepest_lineage(self.root)

    def _get_deepest_lineage(self, root: Taxon) -> List[Taxon]:
        if root is None:
            return []
        
        if not root.children:
            return [root]
        
        deepest_lineage = []

        for child in root.children:
            lineage = self._get_deepest_lineage(child)

            if len(deepest_lineage) < len(lineage):
                deepest_lineage = lineage

        return [root] + deepest_lineage


    def get_average_lineage_length(self) -> float:
        return self._get_average_lineage_length(self.root)


    def _get_average_lineage_length(self, root: Taxon) -> float:
        if root is None:
            return 0
        
        total_length, total_leaves = self._sum_lineage_length(root, 1)

        return total_length / total_leaves

    def _sum_lineage_length(self, root: Taxon, depth: int) -> int:
        if root is None:
            return (0, 0)
        
        if not root.children:
            return (depth, 1)
        
        total_length = 0
        total_leaves = 0

        for child in root.children:
            length_count, leaves_count = self._sum_lineage_length(child, depth + 1)

            total_length = total_length + length_count
            total_leaves = total_leaves+ leaves_count

        return (total_length, total_leaves)