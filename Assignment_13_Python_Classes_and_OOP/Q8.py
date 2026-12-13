"""Q8. Payment Gateway - Abstraction (Intermediate)"""
from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    name = "Payment"

    @staticmethod
    def _validate(amount):
        if amount <= 0:
            raise ValueError(f"Amount must be positive (got {amount}).")

    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def refund(self, amount):
        pass


class CardPayment(PaymentMethod):
    name = "Card"

    def pay(self, amount):
        self._validate(amount)
        print(f"  [{self.name}] PAYMENT of Rs. {amount:,.2f} charged to card.")

    def refund(self, amount):
        self._validate(amount)
        print(f"  [{self.name}] REFUND of Rs. {amount:,.2f} reversed to card.")


class WalletPayment(PaymentMethod):
    name = "Wallet"

    def pay(self, amount):
        self._validate(amount)
        print(f"  [{self.name}] PAYMENT of Rs. {amount:,.2f} deducted from wallet.")

    def refund(self, amount):
        self._validate(amount)
        print(f"  [{self.name}] REFUND of Rs. {amount:,.2f} credited to wallet.")


class BankTransferPayment(PaymentMethod):
    name = "Bank Transfer"

    def pay(self, amount):
        self._validate(amount)
        print(f"  [{self.name}] PAYMENT of Rs. {amount:,.2f} transferred from bank.")

    def refund(self, amount):
        self._validate(amount)
        print(f"  [{self.name}] REFUND of Rs. {amount:,.2f} sent back to bank account.")


def process_transaction(method, amount):
    try:
        method.pay(amount)
    except ValueError as e:
        print(f"  [{method.name}] [Rejected] {e}")


# Extension: new method added WITHOUT changing process_transaction()
class CryptoPayment(PaymentMethod):
    name = "Crypto"

    def pay(self, amount):
        self._validate(amount)
        print(f"  [{self.name}] PAYMENT of Rs. {amount:,.2f} settled via crypto wallet.")

    def refund(self, amount):
        self._validate(amount)
        print(f"  [{self.name}] REFUND of Rs. {amount:,.2f} returned to crypto wallet.")


if __name__ == "__main__":
    methods = [CardPayment(), WalletPayment(), BankTransferPayment(), CryptoPayment()]
    print("Processing payments of Rs. 2,500:")
    for m in methods:
        process_transaction(m, 2500)

    print("\nRefunds:")
    CardPayment().refund(1000)
    WalletPayment().refund(500)

    print("\nInvalid amount test:")
    process_transaction(BankTransferPayment(), -100)
