import random

def start_game():
    border = "="*20
    print(f"{border} GUESS A NUMBER GAME {border}")

    input("Press Enter to Start!")

    print("Customize number to generate, from 1 to N.")
    prompt()

def prompt():
    while True:
        try:
            max_number = int(input("Enter max number: "))

            if max_number <= 0:
                print("\nNumber cannot be zero or negative\n")

            number = random.randint(1, max_number)
            play(max_number, number)
            break
        except ValueError:
            print("\nPlease Enter a positive whole number.\n")

def play_again():
    answer = input("Do you want to play again? (y/n): ").strip().lower()

    if answer == "y":
        print("")
        start_game()
    elif answer == "n":
        print("\nExiting the Program...")
        return

def play(max_num, num):
    print(f"\nGuess the number (between 1 to {max_num})\n"
          f"Note: To Exit the game enter zero or a negative number\n")

    while True:
        try:
            guess = int(input("Enter your guess number: "))
            if guess <= 0:
                print("\nExiting the Program...")
                return
            elif guess > max_num:
                print(f"\nOut of Range! The Number must be between 1 to {max_num} only.\n")
            elif guess > num:
                print("\nToo High. Try a Lower Number.\n")
            elif guess < num:
                print("\nToo Low. Try a Higher Number.\n")
            elif guess == num:
                print("\nCONGRATULATIONS! You Guessed the Number!")
                play_again()
                break

        except ValueError:
             print("\nString and Float is not Accepted.\n")

start_game()