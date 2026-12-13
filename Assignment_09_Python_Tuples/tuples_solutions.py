"""
Assignment 9 - Python Tuples (Questions 11-20)
Rules followed: no loops, no comprehensions, no recursion, no map/filter/reduce,
no lambda, no hardcoded answers.
"""
from math import prod
from operator import itemgetter

# ---------------- LEVEL: BEGINNER ----------------

# Q11. Tuple Indexing
print("Q11. Tuple Indexing")
colors = ("red", "green", "blue", "yellow", "purple")
mid = len(colors) // 2
print("Second:", colors[1])
print("Last:", colors[-1])
print("Middle three:", colors[mid - 1:mid + 2])
print()

# Q12. Tuple Unpacking
print("Q12. Tuple Unpacking")
employee = ("Ali", 28, "Data Engineer", 150000)
name, age, role, salary = employee
print("Name:", name, "| Salary:", salary)
print()

# Q13. Tuple Concatenation
print("Q13. Tuple Concatenation")
tuple1 = (10, 20, 30)
tuple2 = (40, 50, 60)
combined = tuple1 + tuple2
reversed_combined = combined[::-1]
print("Combined:", combined)
print("Reversed:", reversed_combined)
print()

# ---------------- LEVEL: INTERMEDIATE ----------------

# Q14. Count and Locate
print("Q14. Count and Locate")
numbers = (10, 20, 30, 20, 40, 20, 50)
print("Count of 20:", numbers.count(20))
print("First index of 20:", numbers.index(20))
print()

# Q15. Extended Tuple Unpacking
print("Q15. Extended Tuple Unpacking")
data = (100, 200, 300, 400, 500, 600)
first, second, *middle, last = data
print("First:", first, "| Second:", second, "| Last:", last)
print("Remaining (list):", middle)
print()

# Q16. Modify an Immutable Tuple
print("Q16. Modify an Immutable Tuple")
numbers = (10, 20, 30, 40, 50)
pos = numbers.index(30)
new_numbers = numbers[:pos] + (300,) + numbers[pos + 1:]
print("Original:", numbers)
print("New tuple:", new_numbers)
print()

# Q17. Nested Tuple Access
print("Q17. Nested Tuple Access")
students = (
    ("Ali", (85, 90, 88)),
    ("Sara", (92, 87, 95)),
    ("Ahmed", (78, 84, 80))
)
student_dict = dict(students)
sara_second = student_dict["Sara"][1]
ali_avg = sum(student_dict["Ali"]) / len(student_dict["Ali"])
ahmed_high = max(student_dict["Ahmed"])
print("Sara's second score:", sara_second)
print("Ali's average:", round(ali_avg, 2))
print("Ahmed's highest score:", ahmed_high)
print()

# ---------------- LEVEL: ADVANCED ----------------

# Q18. Tuple Sorting
print("Q18. Tuple Sorting")
employees = (
    ("Ali", 80000),
    ("Sara", 120000),
    ("Ahmed", 95000)
)
sorted_employees = tuple(sorted(employees, key=itemgetter(1), reverse=True))
print("Sorted by salary (desc):", sorted_employees)
print()

# Q19. Tuple Matrix
print("Q19. Tuple Matrix")
matrix = ((2, 4, 6), (8, 10, 12), (14, 16, 18))
flat = sum(matrix, ())
size = len(matrix)
diagonal = flat[::size + 1]
diagonal_product = prod(diagonal)
row_sums = (sum(matrix[0]), sum(matrix[1]), sum(matrix[2]))
print("Diagonal:", diagonal)
print("Diagonal product:", diagonal_product)
print("Row sums:", row_sums)
print()

# Q20. Inventory Tuple Challenge
print("Q20. Inventory Tuple Challenge")
records = (
    ("Laptop", 120000, 5),
    ("Mouse", 1500, 20),
    ("Keyboard", 3500, 10)
)
names, prices, quantities = zip(*records)
inventory_value = (records[0][1] * records[0][2]
                   + records[1][1] * records[1][2]
                   + records[2][1] * records[2][2])
most_expensive = max(records, key=itemgetter(1))[0]
reversed_names = names[::-1]
print("Total inventory value:", inventory_value)
print("Most expensive product:", most_expensive)
print("Reversed names:", reversed_names)
