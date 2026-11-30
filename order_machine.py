# Command-line food ordering program.

TAX_RATE = 0.08
ORDERS_FILE = "orders.txt"

def print_store_banner():
    # prints a nice welcoming banner at the start
    print("==============================")
    print("     WELCOME TO PYTHON DINER   ")
    print("==============================")

# Menu dictionary with numbers as keys, items have name, price, and type.
# Keep items of the same category together so the menu prints nicely.
menu = {
    1: {"name": "Cheeseburger", "price": 8.50, "type": "Mains"},
    2: {"name": "Margherita Pizza", "price": 10.00, "type": "Mains"},
    3: {"name": "Spaghetti", "price": 9.50, "type": "Mains"},
    4: {"name": "Chicken Wrap", "price": 7.00, "type": "Mains"},
    5: {"name": "Fries", "price": 3.50, "type": "Sides"},
    6: {"name": "Onion Rings", "price": 4.00, "type": "Sides"},
    7: {"name": "Soda", "price": 2.00, "type": "Drinks"},
    8: {"name": "Lemonade", "price": 2.50, "type": "Drinks"},
    9: {"name": "Ice Cream", "price": 3.50, "type": "Desserts"},
    10: {"name": "Brownie", "price": 4.00, "type": "Desserts"},
}


def format_price(amount):
    return f"${amount:.2f}"


def parse_whole_number(text):
    # makes sure user types a number so it doesn't break
    try:
        number = int(text)
    except ValueError:
        return None
    if number < 0:
        return None
    return number


def print_menu_item(item_number):
    item = menu[item_number]
    print(f"{item_number}. {item['name']} - {format_price(item['price'])}")


def show_menu():
    current_category = ""
    for item_number in menu:
        if menu[item_number]["type"] != current_category:
            current_category = menu[item_number]["type"]
            print("\n" + current_category)
        print_menu_item(item_number)


def search_menu():
    search_text = input("Search for: ").lower()
    found_any = False
    for item_number in menu:
        if search_text in menu[item_number]["name"].lower():
            print_menu_item(item_number)
            found_any = True
    if not found_any:
        print("Nothing found")


def calculate_subtotal(cart):
    subtotal = 0
    for item_number, quantity in cart.items():
        subtotal += menu[item_number]["price"] * quantity
    return subtotal


def show_cart(cart):
    if not cart:
        print("Your cart is empty")
        return
    for item_number, quantity in cart.items():
        line_cost = menu[item_number]["price"] * quantity
        print(f"{quantity} x {menu[item_number]['name']} - {format_price(line_cost)}")
    print(f"Subtotal: {format_price(calculate_subtotal(cart))}")


def add_to_cart(cart, item_number):
    quantity = parse_whole_number(input("How many? "))
    # check if quantity is valid
    if quantity is None or quantity == 0:
        print("Please enter a quantity of 1 or more")
        return
    # adds to what was already there if they order it again
    cart[item_number] = cart.get(item_number, 0) + quantity
    print(f"Added {quantity} x {menu[item_number]['name']}")


def remove_from_cart(cart): #ask which item to remove corresponding to item number
    if not cart:
        print("Your cart is empty")
        return
    show_cart(cart)
    item_number = parse_whole_number(input("Item number to remove: "))
    if item_number in cart:
        del cart[item_number]
        print("Removed")
    else:
        print("That isn't in your cart")


def ask_for_tip_percent():
    tip_percent = parse_whole_number(input("Tip percent (0 for none): "))
    # default to 0 if something goes wrong
    if tip_percent is None:
        print("Not a valid tip, using 0%")
        return 0
    return tip_percent


def save_order(customer_name, cart, total):
    # save order to text file
    try: #to make sure we parse properly
        with open(ORDERS_FILE, "a") as orders_file:
            orders_file.write(f"Order for {customer_name}\n")
            for item_number, quantity in cart.items():
                orders_file.write(f"{quantity} x {menu[item_number]['name']}\n")
            orders_file.write(f"Total: {format_price(total)}\n\n")
    except OSError:
        print("Warning: your order couldn't be saved to the orders file")


def checkout(cart):
    # does the checkout steps and returns true if finished
    if not cart:
        print("Your cart is empty")
        return False

    customer_name = input("Name for the order: ").strip()
    if customer_name == "":
        customer_name = "Guest"

    show_cart(cart)
    subtotal = calculate_subtotal(cart)
    tax = subtotal * TAX_RATE
    tip = subtotal * ask_for_tip_percent() / 100
    total = subtotal + tax + tip

    print(f"Tax: {format_price(tax)}")
    print(f"Tip: {format_price(tip)}")
    print(f"TOTAL: {format_price(total)}")

    save_order(customer_name, cart, total)
    print(f"Thanks {customer_name}, your order is placed!")
    return True


def main():
    print_store_banner()
    # keeps track of items added to cart
    cart = {}
    show_menu()

    while True: 
        print("\nType an item number to add it")
        print("m = menu, s = search, v = view cart, r = remove, c = checkout, q = quit")
        choice = input("> ").strip().lower()
        item_number = parse_whole_number(choice)

        if choice == "q":
            break
        elif choice == "m":
            show_menu()
        elif choice == "s":
            search_menu()
        elif choice == "v":
            show_cart(cart)
        elif choice == "r":
            remove_from_cart(cart)
        elif choice == "c":
            if checkout(cart):
                break
        elif item_number in menu:
            add_to_cart(cart, item_number)
        else:
            print("Not a valid choice")


if __name__ == "__main__":
    main()
