class BankAccount:
    def __init__(self, name, initial_balance=0):
        """Initialize the account with name and balance"""
        self.name = name
        self.balance = initial_balance
        print(f"✅ Account created for {self.name} with initial balance {self.balance}")

    def deposit(self, amount):
        """Deposit money if positive"""
        if amount > 0:
            self.balance += amount
            print(f"💰 Deposited {amount}. New balance is {self.balance}")
        else:
            print("⚠️ Deposit amount must be positive")

    def withdraw(self, amount):
        """Withdraw money if balance is enough"""
        if amount <= 0:
            print("⚠️ Withdrawal amount must be positive")
        elif self.balance >= amount:
            self.balance -= amount
            print(f"🏧 Withdrew {amount}. New balance is {self.balance}")
        else:
            print("🚫 Cannot withdraw. Insufficient balance")

    def get_balance(self):
        """Return current balance"""
        return self.balance


# -----------------------------
# Console App (Menu Driven)
# -----------------------------
def main():
    # Create account
    account = BankAccount("Alice", 100)

    while True:
        print("\n------ Bank Menu ------")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            amount = int(input("Enter amount to deposit: "))
            account.deposit(amount)

        elif choice == "2":
            amount = int(input("Enter amount to withdraw: "))
            account.withdraw(amount)

        elif choice == "3":
            print(f"📌 Current Balance: {account.get_balance()}")

        elif choice == "4":
            print("👋 Thank you for using the Bank App!")
            break

        else:
            print("⚠️ Invalid choice. Please try again.")


# Run the program
if __name__ == "__main__":
    main()