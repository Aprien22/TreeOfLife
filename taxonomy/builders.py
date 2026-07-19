"""
Functions for constructing taxonomy trees.

This module provides reusable builders that create Taxon hierarchies for
testing, examples, and future data import.
"""

from taxonomy.taxon import Taxon


def create_sample_taxonomy() -> Taxon:
    """
    Create and return a small sample taxonomy.

    Returns:
        Taxon: The root taxon (Domain).
    """

    # Domain
    eukarya = Taxon("Eukarya", "Domain")

    # Kingdoms
    animalia = Taxon("Animalia", "Kingdom")
    plantae = Taxon("Plantae", "Kingdom")

    # Phyla
    chordata = Taxon("Chordata", "Phylum")
    annelida = Taxon("Annelida", "Phylum")
    nematoda = Taxon("Nematoda", "Phylum")

    # Build the hierarchy
    eukarya.add_child(animalia)
    eukarya.add_child(plantae)

    animalia.add_child(chordata)
    animalia.add_child(annelida)
    animalia.add_child(nematoda)

    return eukarya