from typing import TypedDict


class Product(TypedDict):
    name: str
    price: float
    quantity: int
    status: str