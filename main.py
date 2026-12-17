
from warehouse.services import (
    add_product,
    calculate_total,
    delete_product,
    get_product_status,
    search_product,
    update_product,
)
from warehouse.storage import load_products, save_products


def show_products(products):
    if not products:
        print("Warehouse is empty")
        return

    for product in products:
        print(f'{product["name"]} - {get_product_status(product)}')
        print(f'Price: {product["price"]}')
        print(f'Quantity: {product["quantity"]}')


def main():
    products = load_products()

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

        try:
            if choice == "1":
                name = input("Product name: ")
                price = float(input("Price: "))
                quantity = int(input("Quantity: "))
                add_product(products, name, price, quantity)
                print("Product added: " + name)

            elif choice == "2":
                show_products(products)

            elif choice == "3":
                name = input("Product name: ")
                amount = int(input("Amount (+/-): "))
                print(update_product(products, name, amount))

            elif choice == "4":
                name = input("Product name: ")
                if delete_product(products, name):
                    print("Product deleted")
                else:
                    print("Product not found")

            elif choice == "5":
                name = input("Search: ")
                found = search_product(products, name)
                if found:
                    for product in found:
                        print(
                            product["name"],
                            product["price"],
                            product["quantity"],
                        )
                else:
                    print("Nothing found")

            elif choice == "6":
                print(f"Total warehouse value: {calculate_total(products)}")

            elif choice == "7":
                save_products(products)
                print("Data saved")

            elif choice == "8":
                save_products(products)
                print("Data saved")
                print("Goodbye")
                break

            else:
                print("Invalid choice")

        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()