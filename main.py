import sys
import os
sys.stdout.reconfigure(encoding='utf-8')

from taxonomy.taxon import Taxon
from taxonomy.taxonomy import Taxonomy
from taxonomy.statistics import (count_total_taxa, 
                                count_by_rank, 
                                count_extinct_by_rank, 
                                get_leaves_count, 
                                get_max_depth, 
                                count_internal_taxa,
                                get_average_branching_factor,
                                get_deepest_lineage,
                                get_average_lineage_length
                            )
from taxonomy.visualization import print_lineage, print_tree, print_list_results, print_by_rank_statistics, print_relationships
from taxonomy.loader import load_taxonomy, load_habitats, load_relationships, load_geograhpic_region
from taxonomy.relationship_type import RelationshipType
from taxonomy.relationships import connect
from environment.environment import Habitat
from environment.environment import GeographicRegion

# 1. Load Files (Taxonomy, Environment)
taxonomy = load_taxonomy("data/enrich_taxonomy.json")
root = taxonomy.root

habitats = load_habitats("data/habitat.json")
geographic_regions = load_geograhpic_region("data/geography.json")

# 2. Build Node Lookup (Taxa + Habitats + Regions)
taxonomy_table = {t.scientific_name.lower(): t for t in taxonomy.get_descendants(root)}
taxonomy_table.update(habitats)
taxonomy_table.update(geographic_regions)

# 3. Load Relationships
load_relationships("data/relationships.csv", taxonomy_table)


def print_menu():
    print("\n" + "=" * 50)
    print("             TREE OF LIFE EXPLORER")
    print("=" * 50)
    print(" 1. View Entire Taxonomy Tree")
    print(" 2. Search Taxon (Details, Lineage, & Relationships)")
    print(" 3. View Taxonomy Statistics")
    print(" 4. Filter Taxa by Rank")
    print(" 5. Filter Taxa by Extinction Status")
    print(" 6. Exit")
    print("=" * 50)


def cli_menu():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print_menu()
        choice = input("Enter choice (1-6): ").strip()
        
        if choice == "1":
            print("\n--- TAXONOMY TREE ---")
            print_tree(root)
            
        elif choice == "2":
            query = input("\nEnter scientific or common name to search: ").strip()
            taxon = taxonomy.search_taxon(query)
            if taxon:
                print("\n" + "-" * 40)
                print(" TAXON DETAILS")
                print("-" * 40)
                print(taxon)
                
                print("\n--- LINEAGE ---")
                ancestors = taxonomy.get_ancestors(taxon)
                print_lineage(ancestors)
                
                print("\n--- RELATIONSHIPS ---")
                print_relationships(taxon)
            else:
                print(f"\nTaxon '{query}' not found.")
                
        elif choice == "3":
            print("\n" + "-" * 40)
            print(" TAXONOMY STATISTICS")
            print("-" * 40)
            print(f"Total Taxa Count           : {count_total_taxa(root)}")
            print(f"Leaves (Terminal Taxa)     : {get_leaves_count(root)}")
            print(f"Max Evolutionary Depth     : {get_max_depth(root)}")
            print(f"Internal Nodes             : {count_internal_taxa(root)}")
            print(f"Average Branching Factor   : {get_average_branching_factor(root):.2f}")
            print(f"Average Lineage Length     : {get_average_lineage_length(root):.2f}")
            
            print("\nDeepest Evolutionary Lineage:")
            print_lineage(get_deepest_lineage(root))
            
            print("\nTaxa counts by Rank:")
            print_by_rank_statistics(count_by_rank(root))
            
            print("Extinct taxa counts by Rank:")
            print_by_rank_statistics(count_extinct_by_rank(root))
            
        elif choice == "4":
            rank = input("\nEnter rank to filter (e.g., Domain, Kingdom, Phylum, Class, Order, Family, Genus, Species): ").strip()
            results = taxonomy.filter_by_rank(rank)
            if results:
                print(f"\n--- Taxa with Rank '{rank}' ({len(results)} found) ---")
                print_list_results(results)
            else:
                print(f"No taxa found with rank '{rank}'.")
                
        elif choice == "5":
            status = input("\nFilter extinct taxa only? (y/n): ").strip().lower()
            extinct_only = (status == 'y')
            results = taxonomy.filter_by_extinction(extinct_only)
            status_str = "Extinct" if extinct_only else "Living"
            print(f"\n--- {status_str} Taxa ({len(results)} found) ---")
            print_list_results(results)
            
        elif choice == "6":
            print("\nThank you for exploring the Tree of Life. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 6.")

        input("Presse Enter to Continue... ")        


if __name__ == "__main__":
    cli_menu()
