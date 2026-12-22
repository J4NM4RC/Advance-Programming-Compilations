# Dictionary to hold bank accounts {Password: {Name : Balance}}
bank_accounts = {
    "0001" : "Juan",
    "0002" : "Tootsie",
    "0003": "Therese",
    "0004": "Forge"
}

account_balances = {
    "Juan": 10000,
    "Tootsie": 15000,
    "Therese": 22500,
    "Forge": 5000,
}

class AtmTransaction:
    def __init__(self):
        self.password = None
        self.account = None
        self.balance = None
        self.cash_out = None
        self.cash_in = None
        self.account_transferred = None
        self.amount_transferred = None

        self.is_deposit = False
        self.is_withdrawal = False
        self._is_funds_transfer = False
        self.is_change_password = False


        self.insert_atm()

    def insert_atm(self):
        print(f"{"=" * 15}MALUPITANG BANKING{"=" * 15}")
        while True:
            try:
                print("\nInsert your ATM card and Tap Enter to Login")# Only assuming that an ATM card is being inserted.
                atm = input()
                if atm == "":
                    print("Processing...")
                    self.enter_password()
                    break
            except ValueError as e:
                print(f"Value Error: {e}")

    def enter_password(self):
        maximum_attempts = 5
        while True:
            try:
                self.password = input("\nEnter your four (4) pin password: ")
                if not self.password:
                    print("\nField cannot be empty.")
                elif self.password in bank_accounts.keys():
                    self.account = bank_accounts[self.password]
                    self.balance = account_balances[self.account]
                    print("\nLogin Successful!")
                    self.display_transaction_selection()
                    break
                else:
                    print("\nIncorrect Password!")
                    maximum_attempts -= 1
                    self.monitor_attempt(maximum_attempts)
            except ValueError as e:
                print(e)

    def monitor_attempt(self, maximum_attempts):
        if maximum_attempts == 0:
            print("\nMaximum Attempt Reach! ATM card locked.")
            print("\nTo retrieve your ATM contact 0912-345-6789")
            print("\nReturning to screen display...\n")
            self.insert_atm()

    def display_transaction_selection(self):
        print(f"\n{"-" * 15}Select Transaction Type{"-" * 15}")
        print("[1] Balance Inquiry")
        print("[2] Cash Withdrawal")
        print("[3] Deposit")
        print("[4] Funds Transfer")
        print("[5] Change PIN")
        print("[6] Receipt Printing")
        print("[7] Exit")
        self.choose_transaction()

    def balance_inquiry(self):
        print(f"\n{"-" * 15}BALANCE INQUIRY{"-" * 15}")
        print(f"Client Name: {self.account}")
        print(f"Current Balance: ${self.balance}")
        self.return_menu()

    def cash_withdrawal(self):
        print("\nNote: To cancel this transaction simply type 'C'")
        print(f"\n{"-" * 15}CASH WITHDRAWAL{"-" * 15}")
        while True:
            try:
                self.cash_out = input("Enter a FIXED amount you wish to withdraw: $")

                if not self.cash_out:
                    print("\nPlease enter an amount.")
                elif self.cash_out == "C" or self.cash_out == "c":
                    self.display_transaction_selection()
                elif int(self.cash_out) <= 0:
                    print("\nError! Please enter a valid amount.")
                elif int(self.cash_out) > self.balance:
                    print("\nInsufficient Balance! Please Enter a sufficient amount.")
                else:
                    self.confirm_transaction()
                    # Updating the value in the Dictionary
                    account_balances[self.account] = self.balance - int(self.cash_out)
                    self.balance = account_balances[self.account]
                    self.is_withdrawal = True
                    print("\nProcessing...")
                    self.return_menu()
                    break
            except ValueError:
                print("\nInvalid Input!")
            except Exception as e:
                print(f"Exception: {e}")


    def deposit(self):
        print("\nNote: To cancel this transaction simply type 'C'")
        print(f"\n{"-" * 15}DEPOSIT{"-" * 15}")
        while True:
            try:
                self.cash_in = input("\nEnter a FIXED amount you wish to deposit: $")
                if not self.cash_in:
                    print("\nPlease enter an amount.")
                elif self.cash_in == "C" or self.cash_in == "c":
                    self.display_transaction_selection()
                elif int(self.cash_in) <= 0:
                    print("\nError! Please enter a valid amount.")
                else:
                    self.confirm_transaction()

                    # Updating the value in the Dictionary
                    account_balances[self.account] = self.balance + int(self.cash_in)
                    self.balance = account_balances[self.account]
                    self.is_deposit = True
                    self.return_menu()
                    break
            except ValueError:
                print("\nInvalid Input!")
            except Exception as e:
                print(f"Exception: {e}")


    def funds_transfer(self):
        print("\nNote: To cancel this transaction simply type 'C'")
        print(f"\n{"-" * 15}FUNDS TRANSFER{"-" * 15}")
        # Validating Account to Ensure it Exists and Client is not transferring money into its own account
        while True:
            try:
                self.account_transferred = input("\nEnter the account you want to transfer money with: ")

                if self.account_transferred == self.account:
                    print("\nOops! It seems that you want to transfer to your own account. Do you want to deposit instead?")
                elif self.account_transferred in account_balances:
                    print("\nProcessing...")
                    break
                else:
                    print("\nAccount not found. Please Ensure To Enter an Existing Account")
            except ValueError or KeyError:
                print("\nInvalid Input! Please Enter a Valid Account.")

        # Getting the amount of money to transfer
        while True:
            try:
                self.amount_transferred = input("\nEnter the amount you wish to transfer: $")
                if not self.amount_transferred:
                    print("\nPlease enter an amount.")
                elif self.amount_transferred == "C" or self.amount_transferred == "c":
                    self.display_transaction_selection()
                elif int(self.amount_transferred) <= 0:
                    print("\nError! Please enter a valid amount.")
                elif int(self.amount_transferred) > self.balance:
                    print("Insufficient Funds to Transfer! Please Transfer a Sufficient Amount or Deposit First.")
                else:
                    self.confirm_transaction()
                    # Updating the value in the Dictionary
                    account_balances[self.account] = self.balance - int(self.amount_transferred)
                    self.balance = account_balances[self.account]

                    # Updating the Dictionary of the account being transferred
                    account_balances[self.account_transferred] = account_balances[self.account_transferred] + int(self.amount_transferred)
                    self._is_funds_transfer = True
                    self.return_menu()
                    break

            except ValueError or KeyError:
                print("\nInvalid Input!")


    def change_pin(self):
        print(f"\n{"-" * 15}CHANGE PIN{"-" * 15}")
        new_password = input("\nEnter your New four (4) pin password: ")
        confirm_password = input("Type your new password again to Confirm your New password: ")

        if not new_password or not confirm_password:
            print(f"\nField{"s" if not new_password and not confirm_password else ""}cannot be Empty.")
        if new_password == self.password:
            print("\nInvalid! Old password cannot be used again.")
        if len(new_password) > 4 or len(new_password) <= 0:
            print("Please Enter a four (4) digit code.")

        print("\nUpdating Password...")

        print(bank_accounts)
        bank_accounts[new_password] = bank_accounts.pop(self.password)
        print(bank_accounts[new_password])
        self.password = new_password
        print(self.password)
        self.is_change_password = True


    def receipt_printing(self):
        print(f"""
{"-" * 15}MALUPITANG BANKING{"-" * 15}
          Eusebio Ave., C. Raymundo St.
             Maybunga, Pasig City
             3rd Floor, Room 306
            Contact: 0917-123-4567
           VAT Reg TIN: 123-456-789
    Issued: 2025-01-01 | Valid Until: 2026-01-01
{"-" * 50}
Transaction Made:
{"  " if self.is_deposit is False else "Deposit\n"}{"  " if self.is_withdrawal is False else "Cash Withdrawal\n"}{"  " if self._is_funds_transfer is False else "Funds Transfer\n"}{"  " if self.is_change_password is False else "Change Pin"}

{"-" * 50}
        Tell us about your experience!
 Send feedback to: feedback@maluitangbanking.ph

         This serves as a SALES INVOICE.
""")

        self.card_withdrawal()

    def card_withdrawal(self):
        print("\nThank You for using the System!")
        input("\nReturning ATM card...\n\nYou can get your ATM now.")
        self.insert_atm()


    def choose_transaction(self):
        while True:
            try:
                transaction = int(input("Enter the number corresponding to the preferred transaction: "))
                if transaction == 1:
                    self.balance_inquiry()
                elif transaction == 2:
                    self.cash_withdrawal()
                elif transaction == 3:
                    self.deposit()
                elif transaction == 4:
                    self.funds_transfer()
                elif transaction == 5:
                    self.change_pin()
                elif transaction == 6:
                    self.receipt_printing()
                elif transaction == 7:
                    self.card_withdrawal()
                else:
                    print("\nOut of Range! Choose between (1-7) only.\n")
            except ValueError:
                print("\nInvalid Input! Choose between (1-7) only.\n")

    def confirm_transaction(self):
        while True:
            try:
                confirm = input("\nConfirm Transaction (Y/N): ").strip().upper()
                if not confirm:
                    print("Field Cannot be Empty")
                if confirm == "Y":
                    print("\nProcessing...")
                    print("\nTransaction Completed!")
                    break
                else:
                    print("\nCancelling Transaction...\n\nReturning to Transaction Menu")
                    self.display_transaction_selection()
            except ValueError as e:
                print(f"ValueError: {e}")

    def return_menu(self):
        input("\nPress Enter to go back in the Transaction Menu")
        self.display_transaction_selection()

if __name__ == "__main__":
    AtmTransaction()


