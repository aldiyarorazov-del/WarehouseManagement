import pytest

from warehouse.models import Product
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
        Product("Keyboard", 250.0, 10),
        Product("Mouse", 50.0, 3),
    ]


def test_add_product(products):
    add_product(products, "Monitor", 500.0, 5)

    assert len(products) == 3
    assert products[-1].name == "Monitor"


@pytest.mark.parametrize(
    ("name", "price", "quantity"),
    [
        ("", 100.0, 5),
        ("Monitor", 0, 5),
        ("Monitor", -10, 5),
        ("Monitor", 100, -1),
    ],
)
def test_add_product_invalid_data(products, name, price, quantity):
    with pytest.raises(ValueError):
        add_product(products, name, price, quantity)


def test_update_product(products):
    result = update_product(products, "Keyboard", 5)

    assert result == "Stock increased"
    assert products[0].quantity == 15


def test_update_product_insufficient_stock(products):
    result = update_product(products, "Mouse", -10)

    assert result == "Not enough products"
    assert products[1].quantity == 3


def test_update_product_zero_amount(products):
    result = update_product(products, "Keyboard", 0)

    assert result == "Nothing changed"


def test_update_product_not_found(products):
    result = update_product(products, "Tablet", 5)

    assert result == "Product not found"


def test_delete_product(products):
    result = delete_product(products, "Keyboard")

    assert result is True
    assert len(products) == 1


def test_delete_product_not_found(products):
    assert delete_product(products, "Tablet") is False


def test_search_product(products):
    result = search_product(products, "key")

    assert len(result) == 1
    assert result[0].name == "Keyboard"


def test_search_product_case_insensitive(products):
    result = search_product(products, "KEYBOARD")

    assert len(result) == 1


def test_calculate_total(products):
    assert calculate_total(products) == 2650.0


def test_calculate_total_empty():
    assert calculate_total([]) == 0


def test_get_product_status(products):
    assert get_product_status(products[0]) == "CHEAP"
    assert get_product_status(products[1]) == "LOW STOCK"
