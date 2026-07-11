# bank.py

class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive!")
        self.balance += amount
        print(f"✅ Deposited £{amount}. New balance: £{self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive!")
        if amount > self.balance:
            raise InsufficientFundsError(f"❌ Not enough funds! Balance: £{self.balance}")
        self.balance -= amount
        print(f"✅ Withdrew £{amount}. New balance: £{self.balance}")

    def __str__(self):
        return f"Account owner: {self.owner} | Balance: £{self.balance}"


def main():
    account = BankAccount("Muhtar", 100)
    print(account)

    while True:
        print("\n1. Deposit  2. Withdraw  3. Check Balance  4. Quit")
        choice = input("Choose: ")

        if choice == "1":
            try:
                amount = float(input("Amount to deposit: £"))
                account.deposit(amount)
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            try:
                amount = float(input("Amount to withdraw: £"))
                account.withdraw(amount)
            except (ValueError, InsufficientFundsError) as e:
                print(f"Error: {e}")

        elif choice == "3":
            print(account)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")

main()