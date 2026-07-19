# Tree of Life

An Interactive Knowledge Graph of Biological Classification

## Project Overview

Tree of Life is a long-term open-source Python project designed to model the biological classification of life on Earth as an interactive knowledge graph. The project will begin with a small, carefully scoped version focused on taxonomy and expand over time into a richer ecosystem of biological relationships, search capabilities, visualization tools, and data integration.

The repository is intentionally structured as a professional starter project for learning, collaboration, and future growth. Every implementation decision will be made by the contributor over time, while this repository provides the documentation, project structure, and scaffolding needed to begin responsibly.

## Motivation

Biological taxonomy is naturally hierarchical, but real-world knowledge about organisms is often relational and interconnected. A graph provides a flexible way to represent relationships between taxa, species, habitats, evolutionary connections, and other biological information.

Using a graph structure makes it possible to:

- Explore how organisms fit within larger biological systems
- Connect taxonomy with additional biological knowledge
- Support future search and traversal features
- Visualize relationships in an intuitive way
- Build a foundation for a larger knowledge graph over time

## Learning Objectives

This project is intended to teach the following programming and software engineering concepts:

- Python Basics
- Functions
- Modules
- Packages
- Object-Oriented Programming
- Classes
- Inheritance
- Composition
- Data Structures
- Trees
- Graphs
- Recursion
- Searching
- Sorting
- Breadth-First Search
- Depth-First Search
- JSON
- CSV
- File Handling
- Databases
- SQLite
- REST APIs
- Testing
- Git
- Documentation
- Visualization
- Software Architecture
- Scalability

## Project Structure

The repository is organized in a clean and minimal layout:

- `taxonomy/`: Core Python package containing taxonomy models, relationship graph logic, statistics helpers, and console visualization utilities.
- `data/`: JSON and CSV structured biological data files used by the application.
- `scripts/`: Python utility scripts (e.g., `populate_taxonomy.py` for API enrichment).
- `main.py`: The entry point for the CLI interactive Tree of Life explorer.
- `pyproject.toml` / `requirements.txt`: Configuration files and dependency list.

## Project Rules

- No implementation inside this README.
- Write clean code.
- Document every public class and function.
- Use type hints.
- Follow PEP 8.
- Separate logic from presentation.
- Write reusable modules.
- Keep functions focused.
- Use meaningful names.

## Project Milestones

The project is structured around key components and achievements:

1. **Taxonomy & Domain Model**: Defining taxon node representations (`taxonomy/taxon.py`, `taxonomy/taxonomic_node.py`).
2. **Relationships Graph**: Connecting taxa with non-taxonomic links (`taxonomy/relationship.py`, `taxonomy/relationships.py`).
3. **Data Loader**: Ingesting biological classifications from JSON and relationships from CSV (`taxonomy/loader.py`).
4. **Data Enrichment**: Fetching common names and descriptions from the GBIF API (`scripts/populate_taxonomy.py`).
5. **Interactive Console Application**: Navigating taxonomy, searching taxa, and displaying statistics (`main.py`).

## Version Roadmap

### Version 1: Manual taxonomy
A small, manually curated taxonomy system with a clear structure for taxa and relationships.

### Version 2: Import JSON
Support importing taxonomy data from JSON files.

### Version 3: Import from APIs
Integrate data from external services and public biological datasets.

### Version 4: Interactive graph visualization
Support interactive exploration of the taxonomy graph.

### Version 5: Search engine
Add search and traversal features for navigating the graph.

### Version 6: Graph database
Introduce persistent storage using a graph-oriented database approach.

### Version 7: Web application
Provide a browser-based interface for exploring the knowledge graph.

### Version 8: Large-scale biological knowledge graph
Expand into a broad, scalable system covering many biological domains.

## Glossary & Terminology

- **Taxonomy**: The science of classifying organisms.
- **Taxon**: A named group in biological classification.
- **Graph**: A structure made of nodes and edges.
- **Node**: An entity in a graph (e.g., a taxonomic rank, habitat, or geographic region).
- **Edge**: A relationship between two nodes (e.g., `PREDATOR_OF`, `LIVES_IN`, `NATIVE_TO`).

## Configuration & Dependencies

Configuration files (`pyproject.toml` and `requirements.txt`) are provided to manage the environment. The project uses standard library packages and `requests` for fetching external biological details.

## License

This project is provided under the MIT License.

## Checklist

- [x] Create the first taxon
- [x] Represent parent-child relationships
- [x] Display taxonomy
- [x] Search by scientific name
- [x] Search by common name
- [x] Load JSON
- [x] Save JSON
- [x] Clean and simplify repository structure