import sqlite3
from io import BytesIO

import pytest
from renovation_calculator.data_loader import load_data
from renovation_calculator.exceptions import DataFileError


def create_database(path):
    with sqlite3.connect(path) as connection:
        connection.executescript("""
            CREATE TABLE categories (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
            CREATE TABLE units (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
            CREATE TABLE renovation_items (
                id INTEGER PRIMARY KEY,
                category_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                unit_id INTEGER NOT NULL,
                price INTEGER NOT NULL
            );
            INSERT INTO categories VALUES (1, 'Матеріали');
            INSERT INTO units VALUES (1, 'м²');
            INSERT INTO renovation_items
                VALUES (1, 1, 'Фарба', 2, 1, 210);
            """)


def test_load_data_reads_joined_records(tmp_path):
    database = tmp_path / "renovation.db"
    create_database(database)

    items, warnings = load_data(database)

    assert items == [
        {
            "category": "Матеріали",
            "name": "Фарба",
            "quantity": 2,
            "unit": "м²",
            "price": 210.0,
        }
    ]
    assert warnings == []


def test_load_data_reads_uploaded_csv():
    uploaded_csv = BytesIO(
        "category,name,quantity,unit,price\n" "Матеріали,Фарба,2,м²,210\n".encode()
    )

    items, warnings = load_data(uploaded_csv)

    assert items == [
        {
            "category": "Матеріали",
            "name": "Фарба",
            "quantity": 2,
            "unit": "м²",
            "price": 210.0,
        }
    ]
    assert warnings == []


def test_load_data_reports_missing_database(tmp_path):
    database = tmp_path / "missing.db"

    with pytest.raises(DataFileError, match="базу даних"):
        load_data(database)

    assert not database.exists()
