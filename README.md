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

The repository is organized to support a professional Python project with clear separation between domain logic, data, tests, and documentation.

- src/: application code and package modules
- data/: data files and placeholders
- taxonomy/: taxonomy-focused components
- relationships/: relationship-focused components
- visualization/: presentation and graph display components
- core/: core application infrastructure
- utils/: reusable helper modules
- tests/: testing structure
- docs/: design, architecture, and contributor documentation
- assets/: project assets and media
- scripts/: project maintenance and utility scripts
- config/: configuration files
- examples/: usage examples and reference material

## Project Rules

- No implementation inside this README.
- Write clean code.
- Document every public class.
- Use type hints.
- Follow PEP 8.
- Separate logic from presentation.
- Write reusable modules.
- Keep functions focused.
- Write tests.
- Use meaningful names.

## Project Milestones

### Milestone 1: Project Foundation
- Goal: Establish the repository structure and documentation baseline.
- Concepts learned: Git, documentation, project organization, packaging.
- Files involved: README.md, pyproject.toml, requirements.txt, docs/.
- Expected outcome: A clear and professional starter repository.
- Success criteria: The project can be understood by a new contributor without implementation code.

### Milestone 2: Domain Model Definition
- Goal: Define the concepts that will represent taxa and relationships.
- Concepts learned: modeling, abstraction, domain analysis, data design.
- Files involved: docs/architecture.md, docs/glossary.md, src/.
- Expected outcome: A shared vocabulary for the project.
- Success criteria: Core terms and categories are clearly documented.

### Milestone 3: Data Layer Preparation
- Goal: Prepare data files and structure for future taxonomy records.
- Concepts learned: JSON, CSV, file handling, data organization.
- Files involved: data/, config/.
- Expected outcome: A consistent place for structured biological data.
- Success criteria: Data files exist and follow a documented layout.

### Milestone 4: Taxonomy Structure
- Goal: Create the early structure for taxonomic organization.
- Concepts learned: trees, hierarchy, recursion, data structures.
- Files involved: taxonomy/, docs/roadmap.md.
- Expected outcome: A clear plan for representing biological rank levels.
- Success criteria: The taxonomy model is documented and ready for future implementation.

### Milestone 5: Relationship Modeling
- Goal: Introduce support for non-taxonomic biological relationships.
- Concepts learned: graphs, edges, relationships, composition.
- Files involved: relationships/, docs/future-features.md.
- Expected outcome: A documented framework for representing additional relationships.
- Success criteria: Relationship concepts are described in a maintainable way.

### Milestone 6: Search and Traversal
- Goal: Prepare the application for future search and exploration workflows.
- Concepts learned: searching, breadth-first search, depth-first search, recursion.
- Files involved: core/, utils/, docs/architecture.md.
- Expected outcome: A documented path for future navigation features.
- Success criteria: The planned traversal strategy is clearly described.

### Milestone 7: Visualization Foundation
- Goal: Prepare the project for future interactive graph visualization.
- Concepts learned: visualization, presentation layers, software architecture.
- Files involved: visualization/, assets/.
- Expected outcome: A clear separation between model and visual presentation.
- Success criteria: Visualization responsibilities are documented.

### Milestone 8: Testing Infrastructure
- Goal: Establish a testing structure for future implementation work.
- Concepts learned: testing, maintainability, quality assurance.
- Files involved: tests/, pyproject.toml.
- Expected outcome: A ready-to-use testing layout.
- Success criteria: The repository contains an explicit testing structure.

### Milestone 9: JSON Import Support
- Goal: Support importing taxonomy data from structured JSON files.
- Concepts learned: JSON, file handling, data validation, configuration.
- Files involved: data/, src/.
- Expected outcome: A clear path for external data ingestion.
- Success criteria: Import expectations are documented.

### Milestone 10: API Integration
- Goal: Prepare for future import workflows from external data sources.
- Concepts learned: REST APIs, requests, system integration.
- Files involved: config/, scripts/, docs/development-guide.md.
- Expected outcome: A documented plan for third-party data sources.
- Success criteria: Integration requirements are clearly described.

### Milestone 11: Persistent Storage
- Goal: Lay the groundwork for using a database in future releases.
- Concepts learned: databases, SQLite, persistence.
- Files involved: core/, docs/architecture.md.
- Expected outcome: A documented storage strategy.
- Success criteria: Storage decisions are captured for future implementation.

### Milestone 12: Scalable Knowledge Graph
- Goal: Prepare the architecture for expanded biological knowledge representation.
- Concepts learned: scalability, software architecture, modular design.
- Files involved: src/, docs/future-features.md.
- Expected outcome: A maintainable roadmap toward large-scale graph growth.
- Success criteria: Long-term growth concerns are addressed in documentation.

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

## Documentation

The documentation folder contains project-specific guidance for architecture, standards, roadmap, and future planning.

## Testing

The testing structure is intentionally prepared for future implementation work. Tests will be added as the project grows.

## Configuration

Configuration files are included to support a professional Python project workflow and future packaging needs.

## License

This project is provided under the MIT License.


## Checklist

- [ ] Create the first taxon
- [ ] Represent parent-child relationships
- [ ] Display taxonomy
- [ ] Search by scientific name
- [ ] Search by common name
- [ ] Load JSON
- [ ] Save JSON
- [ ] Unit tests
- [ ] Documentation