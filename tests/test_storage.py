from warehouse.models import Product
from warehouse.storage import load_products, save_products


def test_save_and_load_products(tmp_path, monkeypatch):
    file_path = tmp_path / "warehouse.json"

    monkeypatch.setattr("warehouse.storage.DATA_FILE", str(file_path))

    products = [
        Product("Keyboard", 250.0, 10),
        Product("Mouse", 50.0, 3),
    ]

    save_products(products)
    loaded_products = load_products()

    assert len(loaded_products) == 2
    assert loaded_products[0] == products[0]
    assert loaded_products[1] == products[1]


def test_load_products_when_file_does_not_exist(tmp_path, monkeypatch):
    file_path = tmp_path / "missing.json"

    monkeypatch.setattr("warehouse.storage.DATA_FILE", str(file_path))

    products = load_products()

    assert products == []