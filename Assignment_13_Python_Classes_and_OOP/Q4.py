"""Q4. Vehicle Rental System - Inheritance (Intermediate)"""


class Vehicle:
    def __init__(self, brand, model, daily_rate):
        self.brand = brand
        self.model = model
        self.daily_rate = daily_rate

    def calculate_rent(self, days):
        if days <= 0:
            raise ValueError("Rental duration must be at least 1 day.")
        return self.daily_rate * days


class Car(Vehicle):
    INSURANCE_FEE = 1000

    def calculate_rent(self, days):
        return super().calculate_rent(days) + Car.INSURANCE_FEE


class Bike(Vehicle):
    DISCOUNT = 0.10

    def calculate_rent(self, days):
        base = super().calculate_rent(days)
        return base - base * Bike.DISCOUNT


if __name__ == "__main__":
    car = Car("Toyota", "Corolla", 5000)
    bike = Bike("Honda", "CD 70", 800)
    days = 3
    print(f"{car.brand} {car.model} for {days} days: Rs. {car.calculate_rent(days)} "
          f"(base {car.daily_rate * days} + insurance {Car.INSURANCE_FEE})")
    print(f"{bike.brand} {bike.model} for {days} days: Rs. {bike.calculate_rent(days)} "
          f"(base {bike.daily_rate * days} - 10% discount)")

    print("\nInvalid duration test:")
    try:
        car.calculate_rent(0)
    except ValueError as e:
        print("  ValueError:", e)
