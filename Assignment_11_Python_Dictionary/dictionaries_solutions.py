"""
Assignment 11 - Python Dictionaries (Questions 31-40)
Rules followed: no loops, no comprehensions, no recursion, no map/filter/reduce,
no lambda, no hardcoded answers.
"""

# ---------------- LEVEL: BEGINNER ----------------

# Q31. Dictionary Access
print("Q31. Dictionary Access")
student = {"name": "Ali", "age": 22, "course": "Python", "marks": 85}
print("Name:", student["name"], "| Marks:", student["marks"])
print("City:", student.get("city", "Karachi"))
print()

# Q32. Update Dictionary
print("Q32. Update Dictionary")
employee = {"name": "Sara", "salary": 100000, "department": "IT"}
employee["salary"] = employee["salary"] * 1.20
employee.update({"bonus": 15000, "department": "Data Engineering"})
print("Updated employee:", employee)
print()

# Q33. Dictionary Methods
print("Q33. Dictionary Methods")
product = {"id": 101, "name": "Laptop", "price": 120000, "stock": 5}
print("Keys:", list(product.keys()))
print("Values:", list(product.values()))
print("Items:", list(product.items()))
stock_value = product.pop("stock")
print("Removed stock value:", stock_value)
print("Product now:", product)
print()

# ---------------- LEVEL: INTERMEDIATE ----------------

# Q34. Merge Dictionaries
print("Q34. Merge Dictionaries")
dict1 = {"a": 10, "b": 20, "c": 30}
dict2 = {"b": 50, "d": 40}
merged = dict1 | dict2
print("Merged:", merged)
print()

# Q35. Student Marks
print("Q35. Student Marks")
marks = {"Ali": 85, "Sara": 92, "Ahmed": 78, "Zain": 88}
print("Highest:", max(marks.values()))
print("Lowest:", min(marks.values()))
print("Average:", sum(marks.values()) / len(marks))
print("Top student:", max(marks, key=marks.get))
print()

# Q36. Nested Employee Records
print("Q36. Nested Employee Records")
employees = {
    "E101": {"name": "Ali", "salary": 80000},
    "E102": {"name": "Sara", "salary": 120000},
    "E103": {"name": "Ahmed", "salary": 95000}
}
print("Sara's salary:", employees["E102"]["salary"])
employees["E101"]["salary"] = employees["E101"]["salary"] * 1.15
print("Ali's new salary:", employees["E101"]["salary"])
total_payroll = (employees["E101"]["salary"]
                 + employees["E102"]["salary"]
                 + employees["E103"]["salary"])
print("Total payroll:", total_payroll)
print()

# Q37. Dictionary Inversion
print("Q37. Dictionary Inversion")
data = {"Python": "Ali", "SQL": "Sara", "AWS": "Ahmed"}
inverse = dict(zip(data.values(), data.keys()))
print("Inverse:", inverse)
print()

# ---------------- LEVEL: ADVANCED ----------------

# Q38. Order Calculation
print("Q38. Order Calculation")
order = {
    "laptop": {"price": 120000, "quantity": 2},
    "mouse": {"price": 1500, "quantity": 5},
    "keyboard": {"price": 3500, "quantity": 3}
}
subtotals = {
    "laptop": order["laptop"]["price"] * order["laptop"]["quantity"],
    "mouse": order["mouse"]["price"] * order["mouse"]["quantity"],
    "keyboard": order["keyboard"]["price"] * order["keyboard"]["quantity"],
}
grand_total = sum(subtotals.values())
after_discount = grand_total * 0.90
print("Subtotals:", subtotals)
print("Grand total:", grand_total)
print("After 10% discount:", after_discount)
print()

# Q39. Employee Performance
print("Q39. Employee Performance")
employees = {
    "Ali": {"python": 90, "sql": 85, "aws": 88},
    "Sara": {"python": 95, "sql": 92, "aws": 90},
    "Ahmed": {"python": 80, "sql": 87, "aws": 84}
}
averages = {
    "Ali": round(sum(employees["Ali"].values()) / len(employees["Ali"]), 2),
    "Sara": round(sum(employees["Sara"].values()) / len(employees["Sara"]), 2),
    "Ahmed": round(sum(employees["Ahmed"].values()) / len(employees["Ahmed"]), 2),
}
sql_scores = {
    "Ali": employees["Ali"]["sql"],
    "Sara": employees["Sara"]["sql"],
    "Ahmed": employees["Ahmed"]["sql"],
}
print("Averages:", averages)
print("Top performer:", max(averages, key=averages.get))
print("Highest SQL score:", max(sql_scores.values()),
      "by", max(sql_scores, key=sql_scores.get))
print()

# Q40. Inventory Management
print("Q40. Inventory Management")
inventory = {
    "P101": {"name": "Laptop", "price": 120000, "stock": 5},
    "P102": {"name": "Mouse", "price": 1500, "stock": 20},
    "P103": {"name": "Keyboard", "price": 3500, "stock": 10}
}
item_values = {
    inventory["P101"]["name"]: inventory["P101"]["price"] * inventory["P101"]["stock"],
    inventory["P102"]["name"]: inventory["P102"]["price"] * inventory["P102"]["stock"],
    inventory["P103"]["name"]: inventory["P103"]["price"] * inventory["P103"]["stock"],
}
print("Total inventory value:", sum(item_values.values()))
print("Most valuable item (price x stock):", max(item_values, key=item_values.get))
inventory["P101"]["stock"] -= 2   # sold two laptops
inventory["P102"]["stock"] -= 5   # sold five mice
print("Updated inventory:", inventory)
