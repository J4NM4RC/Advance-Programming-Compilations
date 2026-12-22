accounts = {
    "Juana": "juanabeadoctor",
    "Miguel": "miguelbemylove",
    "Santo": "SantoBaby"
}

sample_username = "admin"
sample_password = "1234"

def login():
    print(f"{"=" * 20}USER LOG-IN FORM{"=" * 20}")
    while True:
        try:
            username = input("Enter your username: ")
            password = input("Enter your password: ")

            if username == sample_username and password == sample_password:
                successful(username)
            elif not username and not password:
                print("Try again! Both field must not be empty.")
            elif not username or not password:
                print(f"Try again! The {"password" if username else "username"} field must not be empty.")
            elif username != sample_username and password != sample_password:
                print("Incorrect username and password")
            elif username != sample_username or password != sample_password:
                print("Incorrect username or password")
            else:
                print("Login NOT Successful")
        except ValueError or KeyError:
            if ValueError:
                print(f"{ValueError}")
            else:
                print(f"{KeyError}")
        except Exception as e:
            print(f"Exception: {e}")

def dictionary_based_login():
    print(f"{"=" * 20}USER LOG-IN FORM{"=" * 20}")
    while True:
        try:
            username = input("Enter your username: ")
            password = input("Enter your password: ")

            if username in accounts and password == accounts[username]:
                successful(username)
                break
            elif not username and not password:
                print("Both Fields cannot be empty.")
            elif not username or not password:
                print(f"The {"username" if not username else "password"} field cannot be empty.")
            elif username not in accounts:
                print("Username cannot be found!")
            else:
                print("Incorrect username or password!")

        except ValueError or KeyError:
            if ValueError:
                print(f"{ValueError}")
            else:
                print(f"{KeyError}")
        except Exception as e:
            print(f"Exception: {e}")

def successful(username):
    print("\nLogin Successful!")
    print("\nThank you for using the system!")
    print(f"\nWelcome {username}")

    logout()

def logout():
    while True:
        try:
            out = input("\nIf you wish to Log-out, Type 'L'.").strip()
            if out.upper() == "L":
                print("\nLogging out...\n")
                login()
                break
        except ValueError as e:
            print(f"Value Error {e}")

dictionary_based_login()