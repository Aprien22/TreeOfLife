from .taxon import Taxon
from .database import Database
from pathlib import Path
import sqlite3

class Repository:
    def __init__(self, database: Database):
        self.database = database

    def insert_taxon(self, taxon: Taxon) -> None:
        connection = self.database.connect()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO taxa
            (
                api_id, 
                parent_id,
                scientific_name,
                common_name,
                rank,
                rank_order,
                description,
                extinct
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                str(taxon.api_id) if taxon.api_id is not None else None,
                taxon.parent_id,
                taxon.scientific_name,
                taxon.common_name,
                taxon.rank,
                taxon.rank_order,
                taxon.description,
                taxon.extinct,
            ),

        )

        connection.commit()

    def update_taxon(self, taxon: Taxon) -> None:
        if taxon.id is None:
            raise ValueError("Cannot update a taxon that has not been inserted (id is None).")
        
        connection = self.database.connect()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE taxa
            SET
                parent_id = ?,
                scientific_name = ?,
                common_name = ?,
                rank = ?,
                rank_order = ?,
                description =?,
                extinct = ?
            WHERE api_id = ?;
            """,
            (
                taxon.parent_id,
                taxon.scientific_name,
                taxon.common_name,
                taxon.rank,
                taxon.rank_order,
                taxon.description,
                taxon.extinct,
                str(taxon.api_id) if taxon.api_id is not None else None,
            ),
        )

        connection.commit()

    def delete_taxon(self, api_id: int):
        connection = self.database.connect()

        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM taxa
            WHERE api_id = ?;
            """,
            (api_id, )
        )
    
        connection.commit()

    def get_taxon_by_name(self, given_name: str) -> list[Taxon] | None:
        connection = self.database.connect()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT * 
            FROM taxa 
            WHERE scientific_name = ? OR common_name = ?;
            """,
            (given_name, given_name)
        )
        
        rows = cursor.fetchall()
        
        return [self._row_to_taxon(row) for row in rows] if rows else None
    
    def get_taxon_by_api_id(self, api_id: int) -> Taxon | None:
        connection = self.database.connect()
        
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT * 
            FROM taxa 
            WHERE api_id = ?;
            """,
            (api_id,)
        )
        
        row = cursor.fetchone()
        
        return self._row_to_taxon(row) if row else None   
    
    def _row_to_taxon(self, row: sqlite3.Row) -> Taxon:
        return Taxon(
            api_id          = row["api_id"],
            parent_id       = row["parent_id"],
            scientific_name = row["scientific_name"],
            common_name     = row["common_name"],
            rank            = row["rank"],
            rank_order      = row["rank_order"],
            description     = row["description"],
            extinct         = row["extinct"],
        )
    
    def clear_table(self) -> None:
        connection = self.database.connect()
        
        cursor = connection.cursor()
        cursor.execute("DELETE FROM taxa;")

        connection.commit()

    def insert_taxon_tree(self, taxon: Taxon) -> None:
        """Recursively inserts a Taxon and all of its descendants, setting parent_id correctly."""
        # Insert or update the current node
        if taxon.id is None:
            self.insert_taxon(taxon)
        else:
            self.update_taxon(taxon)

        # Recursively insert all children
        for child in taxon.children:
            child.parent_id = taxon.id
            self.insert_taxon_tree(child)

    def get_taxonomy_tree(self) -> Taxon | None:
        connection = self.database.connect()
        cursor = connection.cursor()
        
        cursor.execute("SELECT * FROM taxa;")
        rows = cursor.fetchall()

        if not rows:
            return None
    
        taxa_map = {row["api_id"]: self._row_to_taxon(row) for row in rows}

        root: Taxon | None = None

        for taxon in taxa_map.values():
            if taxon.parent_id is not None:
                parent = taxa_map.get(taxon.parent_id)
                if parent:
                    parent._attach_child(taxon)
            else:
                root = taxon
        
        return root