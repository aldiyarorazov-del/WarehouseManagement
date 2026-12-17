import pytest

from warehouse.services import (
    add_product,
    calculate_total,
    delete_product,
    get_product_status,
    search_product,
    update_product,
)


@pytest.fixture
def products():
    return [
        {
            "name": "Keyboard",
            "price": 250.0,
            "quantity": 10,
            "status": "available",
        },
        {
            "name": "Mouse",
            "price": 50.0,
            "quantity": 3,
            "status": "available",
        },
    ]


def test_add_product(products):
    add_product(products, "Monitor", 500.0, 5)

    assert len(products) == 3
    assert products[-1]["name"] == "Monitor"


def test_add_product_invalid_price(products):
    with pytest.raises(ValueError):
        add_product(products, "Monitor", -10, 5)


def test_update_product(products):
    result = update_product(products, "Keyboard", 5)

    assert result == "Stock increased"
    assert products[0]["quantity"] == 15


def test_update_product_not_found(products):
    result = update_product(products, "Tablet", 5)

    assert result == "Product not found"


def test_delete_product(products):
    result = delete_product(products, "Keyboard")

    assert result is True
    assert len(products) == 1


def test_search_product(products):
    result = search_product(products, "key")

    assert len(result) == 1
    assert result[0]["name"] == "Keyboard"


def test_calculate_total(products):
    assert calculate_total(products) == 2650.0


def test_get_product_status(products):
    assert get_product_status(products[0]) == "CHEAP"
    assert get_product_status(products[1]) == "LOW STOCK"