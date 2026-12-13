"""Q6. Checkout Discount Calculator - Polymorphism (Intermediate)"""


class Customer:
    discount = 0.0
    label = "Customer"

    def final_price(self, amount):
        if amount < 0:
            raise ValueError("Bill amount cannot be negative.")
        return amount - amount * self.discount


class RegularCustomer(Customer):
    discount = 0.05
    label = "Regular"


class PremiumCustomer(Customer):
    discount = 0.10
    label = "Premium"


class VIPCustomer(Customer):
    discount = 0.20
    label = "VIP"


def print_receipt(customer, amount):
    try:
        final = customer.final_price(amount)
        print(f"  {customer.label:<8} | Bill: Rs. {amount:,.2f} | "
              f"Discount: {customer.discount:.0%} | Final: Rs. {final:,.2f}")
    except ValueError as e:
        print(f"  {customer.label:<8} | [Rejected] {e}")


# Extension: added WITHOUT modifying print_receipt()
class GoldCustomer(Customer):
    discount = 0.15
    label = "Gold"


if __name__ == "__main__":
    bill = 10000
    print("Receipts for Rs. 10,000:")
    for c in (RegularCustomer(), PremiumCustomer(), VIPCustomer(), GoldCustomer()):
        print_receipt(c, bill)

    print("\nNegative bill test:")
    print_receipt(VIPCustomer(), -500)
