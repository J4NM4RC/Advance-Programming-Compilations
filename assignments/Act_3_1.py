# Dictionary to store the size and price of pizza
pizza_menu = {
    "Pepperoni": {"Small": 5.00, "Medium": 5.50, "Large": 6.00},
    "Bbq Chicken": {"Small": 5.00, "Medium": 5.40, "Large": 6.00},
    "Prosciutto": {"Small": 3.75, "Medium": 4.25, "Large": 5.00},
    "Vegetarian": {"Small": 5.75, "Medium": 6.25, "Large": 7.00},
    "Margherita": {"Small": 3.75, "Medium": 4.25, "Large": 5.00},
    "Hawaiian": {"Small": 4.50, "Medium": 5.00, "Large": 5.75},
    "Four Cheese": {"Small": 5.25, "Medium": 5.75, "Large": 6.50},
    "Meat Lovers": {"Small": 6.00, "Medium": 6.75, "Large": 7.50},
    "Supreme": {"Small": 5.75, "Medium": 6.50, "Large": 7.25},
    "Buffalo Chicken": {"Small": 5.25, "Medium": 5.75, "Large": 6.50},
    "Mushroom & Truffle": {"Small": 6.50, "Medium": 7.25, "Large": 8.00},
    "Seafood Special": {"Small": 6.75, "Medium": 7.50, "Large": 8.25}
}

# Quantity per size
pizza_quantity = {
    "Pepperoni": {"Small": 3, "Medium": 4, "Large": 3},
    "Bbq Chicken": {"Small": 4, "Medium": 4, "Large": 3},
    "Prosciutto": {"Small": 2, "Medium": 2, "Large": 1},
    "Vegetarian": {"Small": 1, "Medium": 1, "Large": 1},
    "Margherita": {"Small": 1, "Medium": 1, "Large": 0},
    "Hawaiian": {"Small": 0, "Medium": 1, "Large": 0},
    "Four Cheese": {"Small": 0, "Medium": 0, "Large": 0},
    "Meat Lovers": {"Small": 1, "Medium": 2, "Large": 1},
    "Supreme": {"Small": 1, "Medium": 1, "Large": 1},
    "Buffalo Chicken": {"Small": 0, "Medium": 1, "Large": 0},
    "Mushroom & Truffle": {"Small": 3, "Medium": 3, "Large": 3},
    "Seafood Special": {"Small": 1, "Medium": 1, "Large": 1}
}

ordered_pizza = []  # Empty List to store all ordered pizza
total_price = []  # Empty list to store the calculated total price
sales_history = []  # List to store the sales history

def menu():
    # Simple Greeting
    print("🍕 Welcome to Pizza Plaza! Here's our menu:")

    # Menu Header
    print(("=" * 20), "Pizza Menu", ("=" * 20))

    # Pizza Products
    for index, pizza in enumerate(pizza_menu, start=1):
        print(f"[{index}]. {pizza}:")
        for size, price in pizza_menu[pizza].items():
            print(f"{size} {"." * 40} ${price} ")

    # Calling the get_order Function
    get_order()

def get_order():
    while True:
        try:
            # Prompting customer to pick a pizza
            user_input = int(
                input("\nTo place an order, Simply enter the number corresponding to the pizza you prefer: "))

            # Checking if customer input is between 1-12
            if user_input < 1 or user_input > len(pizza_menu):
                print("\nOut of range! Options are from 1-12 only")
                continue  # Loop user_input again

            # Calling get_size function and passing user_input as parameter
            get_size(user_input)
            break  # Will not be read by the program, but typed intendedly just in case

        # Catching Error is customer input a string or character
        except ValueError as e:
            if "invalid literal" in str(e):
                print(
                    "\nInvalid Input! Options are from 1-12 only")  # Customize error message if user input a string or char

        # Catching other possible Error that might occur
        except Exception as e:
            print(f"Error: {e}")

def get_size(user_input):
    # Converting pizza_menu dictionary keys into lists to access them later by index
    pizza_lists = list(pizza_menu.keys())
    chosen_pizza = pizza_lists[user_input - 1]

    while True:
        try:
            # Prompting customer to type the acronym of the preferred pizza size
            size_input = input(f"\nWhat size do you want your {chosen_pizza} pizza? [S, M, L]: ").upper().strip()
            size_map = {"S": "Small", "M": "Medium", "L": "Large"}

            # Checking if the customer input is inside the size map
            if size_input not in size_map:
                print("\nInvalid Input! Please choose from 'S', 'M', 'L'.")
                continue

            # Getting the size on full words (Small, Medium, Large) from the size_map
            pizza_size = size_map[size_input]

            # Passing chosen_pizza and pizza size on the check availability function
            check_availability(chosen_pizza, pizza_size)
            break  # In case of  infinite looping

        # Catching other possible Error that might occur
        except Exception as e:
            print(f"Exception Error: {e}")

def check_availability(chosen_pizza, pizza_size):
    # Getting the quantity of available pizza
    available_pizza = pizza_quantity[chosen_pizza][pizza_size]

    # Checking if available pizza is 0
    if available_pizza == 0:
        print(
            f"\nSorry! We currently don't have {pizza_size} {chosen_pizza}. Please choose a different size or a different pizza instead.")
        get_order()  # Reprompt customer to get another order
    else:
        get_quantity(chosen_pizza, pizza_size, available_pizza)

def get_quantity(chosen_pizza, pizza_size, available_pizza):
    print(f"\nWe have {available_pizza} available {pizza_size} {chosen_pizza} pizza.")
    while True:
        try:
            quantity_wanted = int(input("\nHow many do you want?: "))

            if quantity_wanted <= 0:
                print("\nNo Input! Please Enter the number of quantity you want")
            elif quantity_wanted > available_pizza:
                print(
                    f"\nSorry. We don't have enough {pizza_size} {chosen_pizza} pizza. Can you consider lessening it?:)")
            elif quantity_wanted == available_pizza:
                print(f"\nOh! Thank you for getting all our available {pizza_size} {chosen_pizza} pizza")
                subtract_order_quantity(chosen_pizza, available_pizza, quantity_wanted, pizza_size)
            else:
                subtract_order_quantity(chosen_pizza, available_pizza, quantity_wanted, pizza_size)
            break

        # Catching Error is customer input a string or character
        except ValueError as e:
            if "invalid literal" in str(e):
                print(
                    "\nInvalid Input! Please Enter a Valid quantity.")  # Customize error message if user input a string or char

        # Catching other possible Error that might occur
        except Exception as e:
            print(f"Error: {e}")

def subtract_order_quantity(chosen_pizza, available_pizza, quantity_wanted, pizza_size):
    pizza_quantity[chosen_pizza][pizza_size] = available_pizza - quantity_wanted
    price = pizza_menu[chosen_pizza][pizza_size] * quantity_wanted  # Get the price of the pizza in the dictionary
    total_price.append(price)  # Store the value to the lists

    ordered_pizza.append(f"{quantity_wanted} X {chosen_pizza} ({pizza_size}) {"." * 25} {price}")
    print(f"\n{quantity_wanted} {pizza_size} {chosen_pizza} pizza is added to your cart!")
    ask_add_another()

def ask_add_another():
    while True:
        try:
            reprompt = input("\nWould you like to place another order? (Y/N): ").upper().strip()
            if reprompt == "Y":
                get_order()
                break
            elif reprompt == "N":
                print("\nProceeding to payment...\n")
                calculate_total()
                break
            else:
                print("\nInvalid Input!")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Exception Error: {e}")

def calculate_total():
    total = sum(total_price)

    print(f"\n{"=" * 20}Order Summary{"=" * 20}\n")
    order_summary(total)

def order_summary(total):
    for items in ordered_pizza:
        print(items)
    print(f"{"-" * 55} \nTotal Amount: {" " * 35} ${total}")
    handle_payment(total)

def handle_payment(total):
    while True:
        try:
            payment = int(input("Enter payment: $"))

            if payment < total:
                print("\nPlease Enter a sufficient amount.")
            elif payment >= total:
                print("\nPayment Successful! Thank you for purchasing from our store!")
                change = payment - total
                receipt(total, payment, change)
                break
        except ValueError as e:
            print(f"Error: {e}")

def receipt(total, payment, change):
    print(f"\n{"=" * 20}🍕Pizza Plaza{"=" * 20}")
    print(f"Payment Received: {payment}")
    print(f"Changed: {change:>8.2f}")
    print("=" * 55)
    print("Pizza Ordered:")
    for items in ordered_pizza:
        print(items)
    print(f"{"-" * 55} \nTotal Amount: {" " * 35} $ {total}")
    save_and_clear()

def save_and_clear():
    sales_history.append(ordered_pizza.copy())
    ordered_pizza.clear()
    total_price.clear()
    return_to_menu()

def return_to_menu():
    input("\nPress enter to go back to Menu")
    menu()

menu()
