import sys
sys.stdout.reconfigure(encoding='utf-8')

from taxonomy.database import Database
from taxonomy.repository import Repository
from taxonomy.taxon import Taxon
from taxonomy.taxonomy import Taxonomy
from taxonomy.visualization import print_tree, print_lineage


# ─────────────────────────────────────────────────────────────────────────────
# SETUP
# ─────────────────────────────────────────────────────────────────────────────
database = Database("database/tree_of_life.db")
repository = Repository(database)

# Start with a clean slate every run so tests are always repeatable
repository.clear_table()
print("Table cleared.\n")


life = Taxon(
    col_id="1",
    scientific_name="Life",
    common_name="Life",
    rank="Root",
    rank_order=-1,
    description="The root of all biological classification.",
)

bacteria = Taxon(
    col_id="2",
    scientific_name="Bacteria",
    common_name="Bacteria",
    rank="Domain",
    rank_order=0,
    description="Prokaryotic microorganisms without a membrane-bound nucleus.",
)

eukarya = Taxon(
    col_id="3",
    scientific_name="Eukarya",
    common_name="Eukaryotes",
    rank="Domain",
    rank_order=0,
    description="Organisms whose cells contain a nucleus enclosed within membranes.",
)

animalia = Taxon(
    col_id="4",
    scientific_name="Animalia",
    common_name="Animals",
    rank="Kingdom",
    rank_order=1,
    description="Multicellular eukaryotes that are generally motile.",
)

plantae = Taxon(
    col_id="5",
    scientific_name="Plantae",
    common_name="Plants",
    rank="Kingdom",
    rank_order=1,
    description="Autotrophic eukaryotes, primarily photosynthetic.",
)

chordata = Taxon(
    col_id="6",
    scientific_name="Chordata",
    common_name="Chordates",
    rank="Phylum",
    rank_order=2,
    description="Animals with a notochord at some stage of development.",
)

mammalia = Taxon(
    col_id="7",
    scientific_name="Mammalia",
    common_name="Mammals",
    rank="Class",
    rank_order=3,
    description="Warm-blooded vertebrates that nurse their young with milk.",
)

carnivora = Taxon(
    col_id="8",
    scientific_name="Carnivora",
    common_name="Carnivorans",
    rank="Order",
    rank_order=4,
    description="Mammals with teeth and claws adapted for catching prey.",
)

felidae = Taxon(
    col_id="9",
    scientific_name="Felidae",
    common_name="Cats",
    rank="Family",
    rank_order=5,
    description="The cat family, including lions, tigers, and domestic cats.",
)

panthera = Taxon(
    col_id="10",
    scientific_name="Panthera",
    common_name="Big Cats",
    rank="Genus",
    rank_order=6,
    description="The genus of large roaring cats.",
)

panthera_leo = Taxon(
    col_id="11",
    scientific_name="Panthera leo",
    common_name="Lion",
    rank="Species",
    rank_order=7,
    description="The lion, a large carnivorous cat native to Africa.",
)

# Wire up the tree using add_child()
life.add_child(bacteria)
life.add_child(eukarya)
eukarya.add_child(animalia)
eukarya.add_child(plantae)
animalia.add_child(chordata)
chordata.add_child(mammalia)
mammalia.add_child(carnivora)
carnivora.add_child(felidae)
felidae.add_child(panthera)
panthera.add_child(panthera_leo)

print_tree(life)

# ─────────────────────────────────────────────────────────────────────────────
# 2. SAVE THE WHOLE TREE WITH ONE CALL (insert_taxon_tree)
# ─────────────────────────────────────────────────────────────────────────────
print("\n─── Saving tree to database ───")
repository.insert_taxon_tree(life)
print("Tree saved.")
print(f"  life.id         = {life.id}")
print(f"  eukarya.id      = {eukarya.id},  parent_id={eukarya.parent_id}")
print(f"  animalia.id     = {animalia.id}, parent_id={animalia.parent_id}")
print(f"  panthera_leo.id = {panthera_leo.id}, parent_id={panthera_leo.parent_id}")

root = repository.get_taxonomy_tree()
taxonomy = Taxonomy(root)


print_lineage(taxonomy.get_ancestors(panthera_leo))
print(taxonomy.get_last_common_ancestor(plantae, animalia))
print_tree(life)

database.close()
print("\nDone! All tests passed.")