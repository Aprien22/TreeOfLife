from __future__ import annotations
from dataclasses import dataclass
from typing import TYPE_CHECKING, Optional
from taxonomy.relationship_type import RelationshipType

# Only imported at type-check time to avoid a circular import:
# taxonomic_node -> Relationship -> taxonomic_node
if TYPE_CHECKING:
    from taxonomy.taxonomic_node import TaxonomicNode


@dataclass
class Relationship:
    """Represents a directed edge between any two TaxonomicNode objects."""
    source: TaxonomicNode
    target: TaxonomicNode
    relationship_type: RelationshipType
    description: Optional[str] = None

    def __str__(self):
        """Human-readable format for debugging."""
        base = f"{self.source.name} --[{self.relationship_type.name}]--> {self.target.name}"
        if self.description:
            return f"{base} ({self.description})"
        return base