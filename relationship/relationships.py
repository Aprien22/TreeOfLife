from __future__ import annotations
# taxonomy/relationships.py
from taxonomy.relationship import Relationship
from taxonomy.relationship_type import RelationshipType
from taxonomy.taxonomic_node import TaxonomicNode
from typing import List


def connect(source: TaxonomicNode, target: TaxonomicNode, rel_type: RelationshipType, description: str = None) -> Relationship:
    """
    Creates a directed relationship from source to target and registers it
    on the source node.
    """
    relation = Relationship(
        source=source,
        target=target,
        relationship_type=rel_type,
        description=description,
    )
    source.add_relationship(relation)
    return relation


def disconnect(source: TaxonomicNode, relationship: Relationship) -> None:
    """Removes a relationship from the source node."""
    source.remove_relationship(relationship)


def find_by_type(node: TaxonomicNode, rel_type: RelationshipType) -> List[Relationship]:
    """Returns all relationships of a specific type for the given node."""
    return node.get_relationships(rel_type)

def relationship_exists(source: TaxonomicNode, target: TaxonomicNode, rel_type: RelationshipType) -> bool:
    """Returns True if a specific directed relationship already exists."""
    for rel in source.relationships:
        if rel.target == target and rel.relationship_type == rel_type:
            return True
    return False