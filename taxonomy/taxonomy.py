from typing import List, Optional

from taxonomy.taxon import Taxon

class Taxonomy:
    """Represents a complete taxonomy tree rooted at a single taxon."""

    def __init__(self, root: Taxon):
        """Store the root taxon for the tree."""
        self.root = root

    def search_taxon(self, target_taxon: str) -> Optional[Taxon]:
        """Search the tree for a taxon whose scientific name matches the target."""
        if self.root is None:
            return None

        target = target_taxon.lower()
        if (target in self.root.scientific_name.lower() or target in self.root.common_name.lower()):
                return self.root

        return self._search_recursive(self.root, target)

    def _search_recursive(self, current_taxon: Taxon, target_taxon: str) -> Optional[Taxon]:
        """Recursively search through the children of the current taxon."""
        for child in current_taxon.children:
            if (target_taxon in child.scientific_name.lower() or target_taxon in child.common_name.lower()):
                 return child
             
             
            result = self._search_recursive(child, target_taxon)
            if result:
                return result

        return None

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

    def is_ancestor(self, first_taxon: Taxon, second_taxon: Taxon) -> bool:
        """Return True if the first taxon is an ancestor of the second taxon."""
        if first_taxon is None or second_taxon is None:
            return False

        if first_taxon.rank_order > second_taxon.rank_order:
            return False

        current = second_taxon
        while current is not None:
            if current == first_taxon:
                return True
            current = current.parent

        return False

