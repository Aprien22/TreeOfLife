import sys
sys.stdout.reconfigure(encoding='utf-8')

from taxonomy.database import Database
from taxonomy.repository import Repository
from taxonomy.api_loader import GBIFLoader
from taxonomy.taxonomy import Taxonomy
from taxonomy.visualization import print_tree

def test_gbif_loader():
    PANTHERA_GENUS_ID = "9703"

    print("--- Initializing Test Database ---")
    database = Database("database/tree_of_life.db")
    repository = Repository(database)

    repository.clear_table()

    print("\n--- Initializing GBIF Loader ---")
    loader = GBIFLoader(rate_limit=0.2, depth_limit=None)

    print(f"\n--- Loading Genus Panthera (ID: {PANTHERA_GENUS_ID}) and its children ---")
    root = loader.load(PANTHERA_GENUS_ID, repository)

    if root:
        print("\n--- Verifying Reconstructed Tree in Memory ---")
        print(f"Root: {root.scientific_name} ({root.rank})")
        print(f"Number of direct children: {len(root.children)}")
        for child in root.children:
            print(f"  - {child.scientific_name} ({child.common_name or 'No common name'})")
        
        db_results = repository.get_taxon_by_name("Panthera leo")
        if db_results:
            print("\nRetrieved Panthera leo from Database:")
            print(db_results[0])
        else:
            print("\nWarning: Could not find Panthera leo in the database.")
    else:
        print("\nError: Failed to load tree.")

    
    taxonomy = Taxonomy(root)
    print(root)
    print_tree(root)

    database.close()
    print("\nTest completed.")

if __name__ == "__main__":
    test_gbif_loader()