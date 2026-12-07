from pathlib import Path

APARTMENT_SIZE = 68.00
CATEGORIES = ["Матеріали", "Роботи"]

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR.parent / "7-lesson-hw" / "my_app.db"
