from .taxonomic_node import TaxonomicNode


class Taxon(TaxonomicNode):
    """Represents a single biological classification unit in the taxonomy tree."""

    def __init__(
            self,
            api_id: str | None = None, 
            parent_id: int | None = None, 
            scientific_name: str = "", 
            common_name: str = "", 
            rank: str = "", 
            rank_order: int | None = None, 
            description: str = "", 
            extinct: bool = False, 
            synonyms: list | None = None, 
            parent: "Taxon | None" = None
        ) -> None:
        
        super().__init__(name=scientific_name)

        self.api_id = api_id
        self.parent_id = parent_id
        self.scientific_name = scientific_name
        self.common_name = common_name
        self.rank = rank
        self.rank_order = rank_order if rank_order is not None else 0
        self.description = description
        self.extinct = extinct
        self.synonyms = synonyms or []
        self.parent = parent
        self.children: list[Taxon] = []

    def __str__(self) -> str:
        """Return a readable text representation of the taxon."""
        parent_name = self.parent.scientific_name if self.parent is not None else "None"
        children_name = [child.scientific_name for child in self.children]

        return (
            f"GBIF ID: {self.api_id}\n"
            f"Parent ID: {self.parent_id}\n"
            f"Scientific Name: {self.scientific_name}\n"
            f"Common Name: {self.common_name}\n"
            f"Rank: {self.rank}\n"
            f"Description: {self.description}\n"
            f"Synonyms: {self.synonyms}\n"
            f"Extinct: {self.extinct}\n"
            f"Parent: {parent_name}\n"
            f"Children: {children_name}\n"
        )

    def add_child(self, child: "Taxon") -> None:
        """Attach a child taxon to this parent if the relationship is valid."""
        if child is self:
            print("A taxon cannot be its own child.")
            return

        if child.parent is not None and child.parent is not self:
            print("Child already has a parent.")
            return

        if self.rank_order is not None and child.rank_order is not None:
            if self.rank_order >= child.rank_order:
                print("Child rank must be lower than the parent's rank order.")
                return

        if child not in self.children:
            child.parent = self
            self.children.append(child)

    def remove_child(self, child: "Taxon") -> None:
        """Remove a child relationship from this parent."""
        if child.parent != self:
            print("Not a child of this parent.")
            return

        child.parent = None
        self.children.remove(child)

    def get_depth(self) -> int:
        """Return how many levels above this taxon the root is."""
        depth = 0
        current_taxon: Taxon = self

        while current_taxon.parent is not None:
            current_taxon = current_taxon.parent
            depth += 1

        return depth

    def get_root(self) -> "Taxon":
        """Return the highest ancestor of this taxon."""
        current_taxon: Taxon = self

        while current_taxon.parent is not None:
            current_taxon = current_taxon.parent

        return current_taxon
    
    def _attach_child(self, child: "Taxon") -> None:
        """Attach a child without validation.

        Intended for reconstructing trees from trusted sources
        such as SQLite or an external taxonomy API.
        """

        if child not in self.children:
            child.parent = self
            self.children.append(child)