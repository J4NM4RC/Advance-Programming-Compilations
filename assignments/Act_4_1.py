import random

lottery = [] # Initialized empty lists to store the Winning numbers
six_digits = [] # Lists to store the user six-digit number

# Random 6 Winning Numbers Generator
while len(lottery) != 6:
    number = random.randint(0, 9)
    if number not in lottery:
        lottery.append(number)

print(f"DEBUG: {lottery}")

def start():
    border = f"{"="*20}"
    print(f"{border}WIN A LOTTERY GAME{border}")
    print("\nThe Winning Numbers is between 0 to 9 only. Good Luck!\n")
    print("Enter your six-digit number separated by space (e.g. 1 2 3 4 5 6): ")
    get_number()

def get_number():
    while True:
        six_digits.clear()
        numbers = input("Enter Here: ")

        # Check if user dont input anything
        if not numbers:
            print("\nEmpty Field! Please Enter a Number.\n")
            continue

        # Store all numbers while disregarding all spaces in the temporary lists
        for values in numbers:
            if values.isdigit(): # If digit, convert values to string
                num = int(values) # Using This

                # Check if num is between 0 and 9
                if num in range(0, 10):
                    check(num)

                else:
                    print("\nNumber Must be a positive integer between 0-9 only.\n")
            elif values == " ":
                continue
            else:
                print("\nInvalid! Please Enter a Number!\n")

        validate()  # Calling Validate Function once all values is stored.
def check(num):
    temp = num  # temp var to  check later if there is repeated number

    # Check if there is a repeated number
    if temp in six_digits:
        print(f"\nIt seems that number '{temp}' is repeated. Please Try Again.\n")
    else:
        # Append If there is no repeated numbers
        six_digits.append(num) # e.g [1, 2, 3, 4, 5, 6...,n], [1, 2, 3]

def validate():
    # Get total numbers in the list
    total_num = len(six_digits)

     # Check if user input six numbers
    if total_num == 6:
        display_result()
    elif total_num > 6:
        print("\nOops! It seems you enter more than six digits. Try Again.\n")
    elif total_num < 6:
        print(f"\nIt seems that {6-total_num} number(s) is lacking. Try Again.\n")

def display_result():
    if six_digits == lottery:
        print("\nCongratulations! You Win the Lottery!!\n")
    else:
        print("\nSorry! Better Lack Next Time.\n")
    try_again()

def try_again():
    y_n = input("Do you like to play Again? (y/n): ").strip().lower()

    if y_n == "y":
        print("")
        start()
    elif y_n == "n":
        print("\nExiting the Game...")
    else:
        "Invalid! Options is (y/n) only."

start()

