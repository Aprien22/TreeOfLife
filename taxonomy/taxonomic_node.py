from __future__ import annotations
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from taxonomy.relationship import Relationship


class TaxonomicNode:
    """
    Abstract base for any entity that can participate in a biological relationship.

    Both Taxon (a biological classification unit) and non-taxon entities such as
    Habitat inherit from this class, allowing Relationship to connect any two nodes
    without forcing unrelated concepts (e.g. forests) to pretend they are taxa.
    """

    def __init__(self, name: str) -> None:
        """Store the node's display name and initialise its relationship list."""
        self.name = name
        self.relationships: List[Relationship] = []


    # ------------------------------------------------------------------
    # Relationship management (shared by all node types)
    # ------------------------------------------------------------------

    def add_relationship(self, relationship: Relationship) -> None:
        """Add a relationship if it does not already exist on this node."""
        if relationship not in self.relationships:
            self.relationships.append(relationship)

    def remove_relationship(self, relationship: Relationship) -> None:
        """Remove a specific relationship from this node."""
        if relationship in self.relationships:
            self.relationships.remove(relationship)

    def get_relationships(self, rel_type=None) -> List[Relationship]:
        """Return all relationships, optionally filtered by RelationshipType."""
        if rel_type is None:
            return self.relationships
        return [r for r in self.relationships if r.relationship_type == rel_type]

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r})"
