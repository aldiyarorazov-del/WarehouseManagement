from .constants import (
    EXPENSIVE_PRICE_LIMIT,
    LOW_STOCK_LIMIT,
    NORMAL_PRICE_LIMIT,
    STATUS_AVAILABLE,
    STATUS_CHEAP,
    STATUS_EXPENSIVE,
    STATUS_LOW_STOCK,
    STATUS_NORMAL,
    STATUS_OUT_OF_STOCK,
)
from .models import Product


def add_product(
    products: list[Product],
    name: str,
    price: float,
    quantity: int,
) -> None:
    if not name:
        raise ValueError("Error: name is empty")
    if price <= 0:
        raise ValueError("Error: invalid price")
    if quantity < 0:
        raise ValueError("Error: invalid quantity")

    product: Product = {
        "name": name,
        "price": price,
        "quantity": quantity,
        "status": STATUS_AVAILABLE,
    }
    products.append(product)


def update_product(
    products: list[Product],
    name: str,
    amount: int,
) -> str:
    for product in products:
        if product["name"] == name:
            if amount == 0:
                return "Nothing changed"

            new_quantity = product["quantity"] + amount

            if new_quantity < 0:
                return "Not enough products"

            product["quantity"] = new_quantity
            return "Stock increased" if amount > 0 else "Stock decreased"

    return "Product not found"


def delete_product(products: list[Product], name: str) -> bool:
    for product in products:
        if product["name"] == name:
            products.remove(product)
            return True

    return False


def search_product(products: list[Product], name: str) -> list[Product]:
    return [
        product
        for product in products
        if name.lower() in product["name"].lower()
    ]


def calculate_total(products: list[Product]) -> float:
    return sum(
        product["price"] * product["quantity"]
        for product in products
    )


def get_product_status(product: Product) -> str:
    if product["quantity"] == 0:
        return STATUS_OUT_OF_STOCK
    if product["quantity"] < LOW_STOCK_LIMIT:
        return STATUS_LOW_STOCK
    if product["price"] > EXPENSIVE_PRICE_LIMIT:
        return STATUS_EXPENSIVE
    if product["price"] > NORMAL_PRICE_LIMIT:
        return STATUS_NORMAL

    return STATUS_CHEAP