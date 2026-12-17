import json
from dataclasses import asdict
from pathlib import Path

from .constants import DATA_FILE
from .models import Product


def load_products() -> list[Product]:
    path = Path(DATA_FILE)

    if not path.exists():
        return []

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return [Product(**item) for item in data]


def save_products(products: list[Product]) -> None:
    data = [asdict(product) for product in products]

    with Path(DATA_FILE).open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
