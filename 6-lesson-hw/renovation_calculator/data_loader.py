import csv
import sqlite3
from io import StringIO
from os import PathLike
from pathlib import Path

from .config import CATEGORIES, DB_FILE
from .exceptions import DataFileError, InvalidRowError


def parse_row(row):
    try:
        category = row["category"]
        name = row["name"]

        try:
            quantity = int(row["quantity"])
        except ValueError as error:
            raise InvalidRowError(
                f"Некоректна кількість ('quantity'): '{row['quantity']}'"
            ) from error

        try:
            price = float(row["price"])
        except ValueError as error:
            raise InvalidRowError(
                f"Некоректна ціна ('price'): '{row['price']}'"
            ) from error

    except KeyError as error:
        raise InvalidRowError(f"Немає стовпця '{error.args[0]}'") from error
    except ValueError as error:
        raise InvalidRowError(f"Некоректне значення: {error}") from error

    if category not in CATEGORIES:
        raise InvalidRowError(f"'category' має бути однією з: {', '.join(CATEGORIES)}")
    if name.strip() == "":
        raise InvalidRowError("Значення 'name' пусте")
    if quantity <= 0:
        raise InvalidRowError(
            "Значення 'quantity' не може бути від'ємним чи дорівнювати нулю"
        )
    if (
        price < 0
    ):  # нуль лишаємо, якщо, наприклад, хтось нам безкоштовно щось зробив чи віддав матеріал :)
        raise InvalidRowError("Значення 'price' не може бути від'ємним")

    return {
        "category": category,
        "name": name,
        "quantity": quantity,
        "unit": row["unit"],
        "price": price,
    }


def _read_rows(rows):
    renovation_items, warnings = [], []
    for record_number, row in enumerate(rows, start=1):
        try:
            renovation_items.append(parse_row(row))
        except InvalidRowError as error:
            warnings.append(f"Помилка у записі {record_number}: {error}")
    return renovation_items, warnings


def _read_csv(file):
    return _read_rows(csv.DictReader(file))


def load_data(source=DB_FILE):
    if not isinstance(source, (str, PathLike)):
        try:
            content = source.getvalue().decode("utf-8-sig")
        except (AttributeError, UnicodeDecodeError) as error:
            raise DataFileError("Не вдалося прочитати завантажений CSV файл") from error
        return _read_csv(StringIO(content))

    source_path = Path(source)
    if source_path.suffix.lower() == ".csv":
        try:
            with source_path.open(encoding="utf-8-sig", newline="") as file:
                return _read_csv(file)
        except (OSError, UnicodeDecodeError, csv.Error) as error:
            raise DataFileError(
                f"Не вдалося прочитати CSV файл {source_path}: {error}"
            ) from error

    try:
        database_path = source_path.resolve()
        connection = sqlite3.connect(
            f"file:{database_path.as_posix()}?mode=ro", uri=True
        )
        connection.row_factory = sqlite3.Row
        try:
            rows = connection.execute("""
                SELECT
                    c.name AS category,
                    ri.name AS name,
                    ri.quantity AS quantity,
                    u.name AS unit,
                    ri.price AS price
                FROM renovation_items as ri
                JOIN categories as c ON ri.category_id = c.id
                JOIN units as u ON ri.unit_id = u.id
                ORDER BY ri.id
                """).fetchall()
        finally:
            connection.close()
    except (OSError, sqlite3.Error) as error:
        raise DataFileError(
            f"Не вдалося прочитати базу даних {source}: {error}"
        ) from error

    return _read_rows(rows)
