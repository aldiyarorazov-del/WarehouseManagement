
import json
import os
import random

products = []
total = 0
status = "active"

def add_product(name, price, quantity, items=[]):
    global total
    if name == "":
        print("Error: name is empty")
    elif price <= 0:
        print("Error: invalid price")
    elif quantity < 0:
        print("Error: invalid quantity")
    else:
        product = {
            "name": name,
            "price": price,
            "quantity": quantity,
            "status": "available"
        }
        items.append(product)
        products.append(product)
        total = total + price * quantity
        print("Product added: " + name)

def show_products():
    if len(products) == 0:
        print("Warehouse is empty")
    else:
        for p in products:
            if p["quantity"] == 0:
                print(p["name"] + " - OUT OF STOCK")
            elif p["quantity"] < 5:
                print(p["name"] + " - LOW STOCK")
            elif p["price"] > 1000:
                print(p["name"] + " - EXPENSIVE")
            elif p["price"] > 500:
                print(p["name"] + " - NORMAL")
            else:
                print(p["name"] + " - CHEAP")
            print("Price: " + str(p["price"]))
            print("Quantity: " + str(p["quantity"]))

def update_product(name, amount):
    global total
    for p in products:
        if p["name"] == name:
            if amount > 0:
                p["quantity"] = p["quantity"] + amount
                total = total + p["price"] * amount
                print("Stock increased")
            elif amount < 0:
                if p["quantity"] + amount >= 0:
                    p["quantity"] = p["quantity"] + amount
                    total = total + p["price"] * amount
                    print("Stock decreased")
                else:
                    print("Not enough products")
            else:
                print("Nothing changed")
            return
    print("Product not found")

def delete_product(name):
    global total
    for p in products:
        if p["name"] == name:
            total = total - p["price"] * p["quantity"]
            products.remove(p)
            print("Product deleted")
            return
    print("Product not found")

def search_product(name):
    found = False
    for p in products:
        if name.lower() in p["name"].lower():
            print(p["name"], p["price"], p["quantity"])
            found = True
    if found == False:
        print("Nothing found")

def calculate_total():
    global total
    total = 0
    for p in products:
        total += p["price"] * p["quantity"]
    print("Total warehouse value: " + str(total))

def save_data():
    file = open("warehouse.json", "w")
    json.dump(products, file)
    file.close()
    print("Data saved")

def load_data():
    global products
    if os.path.exists("warehouse.json"):
        file = open("warehouse.json", "r")
        products = json.load(file)
        file.close()
        print("Data loaded")

def main():
    load_data()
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

        if choice == "1":
            name = input("Product name: ")
            price = float(input("Price: "))
            quantity = int(input("Quantity: "))
            add_product(name, price, quantity)
        elif choice == "2":
            show_products()
        elif choice == "3":
            name = input("Product name: ")
            amount = int(input("Amount (+/-): "))
            update_product(name, amount)
        elif choice == "4":
            name = input("Product name: ")
            delete_product(name)
        elif choice == "5":
            name = input("Search: ")
            search_product(name)
        elif choice == "6":
            calculate_total()
        elif choice == "7":
            save_data()
        elif choice == "8":
            save_data()
            print("Goodbye")
            break
        else:
            print("Invalid choice")

main()
