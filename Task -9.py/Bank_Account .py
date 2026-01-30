# bank_account.py
# Task 10: Object-Oriented Programming (OOP)
# Python Developer Internship

class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.__balance = balance  # Encapsulation (private attribute)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ₹{amount}. New balance: ₹{self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn ₹{amount}. Remaining balance: ₹{self.__balance}")
        else:
            print("Insufficient balance.")

    def get_balance(self):
        return self.__balance

class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance=0, interest_rate=0.05):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate

    def get_balance(self):
        interest = super().get_balance() * self.interest_rate
        return super().get_balance() + interest

if __name__ == "__main__":
    acc1 = BankAccount("Pavan", 5000)
    acc2 = SavingsAccount("Ravi", 10000)

    acc1.deposit(2000)
    acc1.withdraw(1500)
    print("Final Balance:", acc1.get_balance())

    print("\nSavings Account Balance with Interest:")
    print(acc2.get_balance())