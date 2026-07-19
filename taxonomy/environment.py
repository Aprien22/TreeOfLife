"""
    Represents an environmental setting where organisms live.

    A Habitat is a TaxonomicNode so it can be the target of relationships
    such as LIVES_IN or NATIVE_TO, but it is not a biological classification
    unit and carries none of Taxon's hierarchical or rank-based logic.
"""

from taxonomy.taxonomic_node import TaxonomicNode

class Habitat(TaxonomicNode):
    def __init__(self, habitat_name: str, biome: str = "", description: str = "",) -> None:
        """Represents a type of ecological environment (e.g., Rainforest)."""
        super().__init__(habitat_name)
        self.biome = biome
        self.description = description

    def __str__(self) -> str:
        parts = [f"Habitat: {self.name}"]
        if self.biome:
            parts.append(f"Biome: {self.biome}")
        if self.description:
            parts.append(f"Description: {self.description}")
        return "\n".join(parts)


class GeographicRegion(TaxonomicNode):
    
    def __init__(self, country_name: str, continent: str = "", country_code: str = "", description: str = "") -> None:
        """Represents a specific place on Earth (e.g., Madagascar)."""
        super().__init__(country_name)
        self.continent = continent
        self.country_code = country_code
        self.description = description

    def __str__(self) -> str:
        parts = [f"Country: {self.name}"]
        if self.continent:
            parts.append(f"Continent: {self.continent}")
        if self.country_code:
            parts.append(f"Country Code: {self.country_code}")
        if self.description:
            parts.append(f"Description: {self.description}")
        return "\n".join(parts)

