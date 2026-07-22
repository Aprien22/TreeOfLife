# taxonomy/relationship_type.py
from enum import Enum, auto

class RelationshipType(Enum):
    """Defines the types of biological relationships allowed in the system."""
    PARENT_OF = auto()      # Taxonomic hierarchy (already covered by tree, but useful for general graphs)
    PREDATOR_OF = auto()
    PREY_OF = auto()
    LIVES_IN = auto()
    NATIVE_TO = auto()
    PARASITE_OF = auto()
    HOST_OF = auto()
    POLLINATES = auto()
    SYMBIOTIC_WITH = auto()
    RELATED_TO = auto()   