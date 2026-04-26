# ============================================================
#  Exercise 3: Online Shopping Cart System
# ============================================================

# Predefined product catalog
PRODUCTS = [
    {"id": 1, "name": "Notebook",    "price": 59.99,  "stock": 10},
    {"id": 2, "name": "Ballpen Set", "price": 35.00,  "stock": 20},
    {"id": 3, "name": "Ruler",       "price": 25.00,  "stock": 15},
    {"id": 4, "name": "Scissors",    "price": 80.00,  "stock":  8},
    {"id": 5, "name": "Stapler",     "price": 150.00, "stock":  5},
    {"id": 6, "name": "Calculator",  "price": 320.00, "stock":  3},
    {"id": 7, "name": "Highlighter", "price": 45.00,  "stock": 12},
    {"id": 8, "name": "Folder",      "price": 30.00,  "stock": 25},
]

cart = {}  # { product_id: quantity }


def display_products():
    print("\n--- Available Products ---")
    print("{:<5} {:<20} {:>10} {:>8}".format("ID", "Product", "Price", "Stock"))
    print("-" * 48)
    for p in PRODUCTS:
        available = p["stock"] - cart.get(p["id"], 0)
        stock_label = f"{available}" if available > 0 else "Out of stock"
        print("{:<5} {:<20} {:>10.2f} {:>8}".format(
            p["id"], p["name"], p["price"], stock_label))


def display_cart():
    if not cart:
        print("\nYour cart is empty.")
        return

    print("\n--- Your Cart ---")
    print("{:<20} {:>6} {:>10} {:>12}".format("Product", "Qty", "Unit Price", "Subtotal"))
    print("-" * 52)
    total = 0.0
    for pid, qty in cart.items():
        p = next(p for p in PRODUCTS if p["id"] == pid)
        subtotal = p["price"] * qty
        total += subtotal
        print("{:<20} {:>6} {:>10.2f} {:>12.2f}".format(
            p["name"], qty, p["price"], subtotal))
    print("-" * 52)
    print(f"{'TOTAL':>40}  PHP {total:>9.2f}")


def add_to_cart():
    display_products()
    try:
        pid = int(input("\nEnter product ID to add: "))
    except ValueError:
        print("Invalid input. Please enter a product ID number.")
        return

    product = next((p for p in PRODUCTS if p["id"] == pid), None)
    if product is None:
        print(f"Error: No product with ID {pid}.")
        return

    available = product["stock"] - cart.get(pid, 0)
    if available <= 0:
        print(f'Error: "{product["name"]}" is out of stock.')
        return

    try:
        qty = int(input(f"How many? (Available: {available}): "))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    if qty <= 0:
        print("Quantity must be at least 1.")
        return
    if qty > available:
        print(f"Error: Only {available} unit(s) available. Cannot add {qty}.")
        return

    cart[pid] = cart.get(pid, 0) + qty
    print(f'Success: {qty}x "{product["name"]}" added to cart.')


def remove_from_cart():
    if not cart:
        print("Your cart is already empty.")
        return

    display_cart()
    try:
        pid = int(input("\nEnter product ID to remove: "))
    except ValueError:
        print("Invalid input. Please enter a product ID number.")
        return

    if pid not in cart:
        print(f"Error: Product ID {pid} is not in your cart.")
        return

    product = next(p for p in PRODUCTS if p["id"] == pid)

    try:
        qty = int(input(f'How many to remove? (In cart: {cart[pid]}): '))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    if qty <= 0:
        print("Quantity must be at least 1.")
        return
    if qty > cart[pid]:
        print(f"Error: You only have {cart[pid]} of that item in the cart.")
        return

    cart[pid] -= qty
    if cart[pid] == 0:
        del cart[pid]
    print(f'Success: {qty}x "{product["name"]}" removed from cart.')


def checkout():
    if not cart:
        print("Your cart is empty. Nothing to checkout.")
        return

    display_cart()
    confirm = input("\nProceed to checkout? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("Checkout cancelled.")
        return

    # Deduct stock
    for pid, qty in cart.items():
        product = next(p for p in PRODUCTS if p["id"] == pid)
        product["stock"] -= qty

    total = sum(
        next(p for p in PRODUCTS if p["id"] == pid)["price"] * qty
        for pid, qty in cart.items()
    )

    cart.clear()
    print(f"\nCheckout successful! Total paid: PHP {total:.2f}")
    print("Thank you for your purchase!")


def shopping_menu():
    print("\n" + "=" * 40)
    print("    ONLINE SHOPPING CART SYSTEM")
    print("=" * 40)
    while True:
        print("\n[1] View products")
        print("[2] Add item to cart")
        print("[3] Remove item from cart")
        print("[4] View cart")
        print("[5] Checkout")
        print("[6] Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            display_products()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            remove_from_cart()
        elif choice == "4":
            display_cart()
        elif choice == "5":
            checkout()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-6.")


if __name__ == "__main__":
    shopping_menu()