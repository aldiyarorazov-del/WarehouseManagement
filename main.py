from warehouse.models import Product
from warehouse.services import (
    add_product,
    calculate_total,
    delete_product,
    get_product_status,
    search_product,
    update_product,
)
from warehouse.storage import load_products, save_products


def show_products(products: list[Product]) -> None:
    if not products:
        print("Warehouse is empty")
        return

    for product in products:
        print(f"{product.name} - {get_product_status(product)}")
        print(f"Price: {product.price}")
        print(f"Quantity: {product.quantity}")


def handle_add(products: list[Product]) -> None:
    name = input("Product name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    add_product(products, name, price, quantity)
    print("Product added: " + name)


def handle_show(products: list[Product]) -> None:
    show_products(products)


def handle_update(products: list[Product]) -> None:
    name = input("Product name: ")
    amount = int(input("Amount (+/-): "))
    print(update_product(products, name, amount))


def handle_delete(products: list[Product]) -> None:
    name = input("Product name: ")

    if delete_product(products, name):
        print("Product deleted")
    else:
        print("Product not found")


def handle_search(products: list[Product]) -> None:
    name = input("Search: ")
    found = search_product(products, name)

    if found:
        for product in found:
            print(product.name, product.price, product.quantity)
    else:
        print("Nothing found")


def handle_total(products: list[Product]) -> None:
    print(f"Total warehouse value: {calculate_total(products)}")


def handle_save(products: list[Product]) -> None:
    save_products(products)
    print("Data saved")


def handle_exit(products: list[Product]) -> bool:
    handle_save(products)
    print("Goodbye")
    return False


def main() -> None:
    products = load_products()

    actions = {
        "1": handle_add,
        "2": handle_show,
        "3": handle_update,
        "4": handle_delete,
        "5": handle_search,
        "6": handle_total,
        "7": handle_save,
        "8": handle_exit,
    }

    while True:
        print("\n=== WAREHOUSE MANAGEMENT ===")
        print("1. Add product")
        print("2. Show products")
        print("3. Update stock")
        print("4. Delete product")
        print("5. Search product")
        print("6. Calculate total")
        print("7. Save data")
        print("8. Exit")

        choice = input("Choose: ")

        action = actions.get(choice)

        if action is None:
            print("Invalid choice")
            continue

        try:
            result = action(products)

            if choice == "8" and result is False:
                break

        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
