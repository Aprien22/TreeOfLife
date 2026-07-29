import sys
sys.stdout.reconfigure(encoding='utf-8')

from taxonomy.database import Database
from taxonomy.repository import Repository
from taxonomy.api_loader import GBIFLoader
from taxonomy.taxonomy import Taxonomy
from taxonomy.visualization import print_tree

def test_gbif_loader():
    PROCYONIDAE = "5311"

    print("--- Initializing Test Database ---")
    database = Database("database/tree_of_life.db")
    repository = Repository(database)

    repository.clear_table()

    print("\n--- Initializing GBIF Loader ---")
    loader = GBIFLoader(rate_limit=0.1, depth_limit=None)

    print(f"\n--- Loading Family PROCYONIDAE (ID: {PROCYONIDAE}) and its children ---")
    loader.load(PROCYONIDAE, repository)
    root = repository.get_taxonomy_tree()
    
    taxonomy = Taxonomy(root)
    print(root)
    print_tree(root)

    database.close()
    print("\nTest completed.")

if __name__ == "__main__":
    test_gbif_loader()