CREATE TABLE IF NOT EXISTS taxa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    col_id TEXT UNIQUE,
    parent_id INTEGER,
    scientific_name TEXT NOT NULL,
    common_name TEXT,
    rank TEXT NOT NULL,
    rank_order INTEGER NOT NULL,
    description TEXT,
    extinct BOOLEAN NOT NULL DEFAULT FALSE,

    FOREIGN KEY(parent_id)
        REFERENCES taxa(id)
        ON DELETE CASCADE
);