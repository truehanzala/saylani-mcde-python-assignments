"""Q2. Secure Bank Account - Encapsulation (Intermediate)"""


class BankAccount:
    def __init__(self, holder_name, pin, opening_balance=0):
        self.holder_name = holder_name   # public
        self.__balance = opening_balance  # private
        self.__pin = pin                  # private

    def __check_pin(self, pin):
        return pin == self.__pin

    def deposit(self, amount):
        if amount <= 0:
            print(f"  [Rejected] Deposit must be positive (got {amount}).")
            return False
        self.__balance += amount
        print(f"  [OK] Deposited Rs. {amount}.")
        return True

    def withdraw(self, amount, pin):
        if not self.__check_pin(pin):
            print("  [Rejected] Incorrect PIN.")
            return False
        if amount <= 0:
            print(f"  [Rejected] Withdrawal must be positive (got {amount}).")
            return False
        if amount > self.__balance:
            print(f"  [Rejected] Insufficient balance for Rs. {amount}.")
            return False
        self.__balance -= amount
        print(f"  [OK] Withdrew Rs. {amount}.")
        return True

    def get_balance(self, pin):
        if not self.__check_pin(pin):
            print("  [Rejected] Incorrect PIN.")
            return None
        return self.__balance


if __name__ == "__main__":
    acc1 = BankAccount("Ali", pin=1234, opening_balance=5000)
    acc2 = BankAccount("Sara", pin=4321)

    print("Successful deposit:")
    acc1.deposit(3000)
    print("Successful withdrawal:")
    acc1.withdraw(2000, 1234)
    print(f"{acc1.holder_name}'s balance: Rs. {acc1.get_balance(1234)}")

    print("\nRejected operations:")
    acc2.deposit(-500)            # negative deposit
    acc2.withdraw(1000, 4321)     # exceeds balance
    acc1.withdraw(100, 9999)      # wrong PIN
    acc1.get_balance(1111)        # wrong PIN

    print("\nExtension - why double underscores are not true security:")
    print("  Direct mangled access acc1._BankAccount__balance =", acc1._BankAccount__balance)
    print("  Double underscores only trigger name mangling (renaming). They prevent")
    print("  accidental access and name clashes, but anyone can still reach the data")
    print("  via '_ClassName__attr'. Python has no true private access control.")
