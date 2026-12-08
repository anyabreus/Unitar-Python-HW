import sqlite3
from pathlib import Path

import pandas as pd

DB_FILE = Path(__file__).resolve().parent / "my_app.db"

conn = sqlite3.connect(DB_FILE)

try:
    renovation_items = pd.read_sql_query("SELECT * FROM renovation_items", conn)
    print("Renovation Items:\n", renovation_items)

    unit_query = """
    SELECT u.name
    FROM units AS u
    LEFT JOIN renovation_items AS ri ON ri.unit_id = u.id
    WHERE ri.unit_id IS NULL;
    """
    unused_units = pd.read_sql_query(unit_query, conn)
    print("\nUnused Units:\n", unused_units)

    category_query = """
    SELECT ri.name, ri.price, c.name AS category
    FROM renovation_items AS ri
    JOIN categories AS c ON ri.category_id = c.id
    WHERE c.name = ?;
    """
    category = "Матеріали"
    items = pd.read_sql_query(category_query, conn, params=(category,))
    print("\nItems in Category:\n", items)
finally:
    conn.close()
