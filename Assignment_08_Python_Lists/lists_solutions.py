"""
Assignment 8 - Python Lists (Questions 1-10)
Rules followed: no loops, no comprehensions, no recursion, no map/filter/reduce,
no hardcoded answers. Only indexing, slicing, operators, built-ins and list methods.
"""

# ---------------- LEVEL: BEGINNER ----------------

# Q1. Accessing List Elements
print("Q1. Accessing List Elements")
numbers = [10, 20, 30, 40, 50, 60, 70]
first = numbers[0]
middle = numbers[len(numbers) // 2]
last = numbers[-1]
print("First:", first, "| Middle:", middle, "| Last:", last)
print("Original list:", numbers)
print()

# Q2. List Slicing
print("Q2. List Slicing")
numbers = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
first_five = numbers[:5]
last_four = numbers[-4:]
every_second_reversed = numbers[::-2]
print("First five:", first_five)
print("Last four:", last_four)
print("Every second element (reverse):", every_second_reversed)
print()

# Q3. List Modification
print("Q3. List Modification")
fruits = ["apple", "banana", "cherry", "mango"]
fruits[fruits.index("banana")] = "orange"
fruits.insert(2, "grapes")
fruits.remove("cherry")
print("Modified fruits:", fruits)
print()

# ---------------- LEVEL: INTERMEDIATE ----------------

# Q4. Reverse Without reverse()
print("Q4. Reverse Without reverse()")
numbers = [12, 45, 23, 67, 89, 34]
reversed_numbers = numbers[::-1]
print("Original:", numbers)
print("Reversed:", reversed_numbers)
print()

# Q5. Second Largest Unique Number
print("Q5. Second Largest Unique Number")
numbers = [45, 12, 89, 34, 89, 67, 45, 23]
unique_sorted = sorted(set(numbers))
second_largest = unique_sorted[-2]
print("Second largest unique number:", second_largest)
print()

# Q6. Rotate a List
print("Q6. Rotate a List")
numbers = [10, 20, 30, 40, 50, 60]
k = 2
k = k % len(numbers)
rotated = numbers[-k:] + numbers[:-k]
print("Rotated right by", k, ":", rotated)
print()

# Q7. Remove Duplicates, Preserve Order
print("Q7. Remove Duplicates, Preserve Order")
numbers = [10, 20, 10, 30, 20, 40, 30, 50]
unique_ordered = list(dict.fromkeys(numbers))
print("Without duplicates:", unique_ordered)
print()

# ---------------- LEVEL: ADVANCED ----------------

# Q8. Flatten a Nested List
print("Q8. Flatten a Nested List")
data = [[10, 20], [30, 40], [50, 60]]
flattened = sum(data, [])
print("Flattened:", flattened)
print()

# Q9. Extract Data from a Matrix
print("Q9. Extract Data from a Matrix")
matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
flat = sum(matrix, [])
size = len(matrix)
main_diagonal = flat[::size + 1]                      # positions 0, 4, 8
secondary_diagonal = flat[size - 1:len(flat) - 1:size - 1]  # positions 2, 4, 6
middle_column = list(list(zip(*matrix))[size // 2])
print("Main diagonal:", main_diagonal, "Sum:", sum(main_diagonal))
print("Secondary diagonal:", secondary_diagonal, "Sum:", sum(secondary_diagonal))
print("Middle column:", middle_column, "Sum:", sum(middle_column))
print()

# Q10. List Transformation Challenge
print("Q10. List Transformation Challenge")
data = [15, 5, 25, 10, 35, 20, 30]
unique_sorted = sorted(set(data))
three_largest_asc = unique_sorted[-3:]
two_smallest_desc = unique_sorted[:2][::-1]
result = three_largest_asc + two_smallest_desc
print("Result:", result)
