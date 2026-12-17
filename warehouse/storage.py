import json
from pathlib import Path

from .constants import DATA_FILE
from .models import Product


def load_products() -> list[Product]:
    path = Path(DATA_FILE)

    if not path.exists():
        return []

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_products(products: list[Product]) -> None:
    with Path(DATA_FILE).open("w", encoding="utf-8") as file:
        json.dump(products, file, ensure_ascii=False, indent=4)