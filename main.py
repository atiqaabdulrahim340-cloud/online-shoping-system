products = {
    1: {"name": "Laptop", "price": 80000},
    2: {"name": "Mobile", "price": 40000},
    3: {"name": "Headphones", "price": 3000}
}

cart = []

def show_products():
    print("\nAvailable Products:")
    for key, product in products.items():
        print(key, product["name"], "-", product["price"], "PKR")

def add_to_cart():
    show_products()
    choice = int(input("\nEnter product number: "))

    if choice in products:
        cart.append(products[choice])
        print("Product added to cart!")
    else:
        print("Invalid product number.")

def view_cart():
    total = 0
    print("\nYour Shopping Cart:")

    for item in cart:
        print(item["name"], "-", item["price"], "PKR")
        total += item["price"]

    print("Total:", total, "PKR")

def main():
    while True:
        print("\n===== ONLINE SHOPPING SYSTEM =====")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_products()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            view_cart()
        elif choice == "4":
            print("Thank you for shopping!")
            break
        else:
            print("Invalid choice!")

main()
