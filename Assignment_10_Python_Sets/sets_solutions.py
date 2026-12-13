"""
Assignment 10 - Python Sets (Questions 21-30)
Rules followed: no loops, no comprehensions, no recursion, no map/filter/reduce,
no hardcoded answers. Only set operators and methods.
"""

# ---------------- LEVEL: BEGINNER ----------------

# Q21. Unique Values
print("Q21. Unique Values")
numbers = [10, 20, 10, 30, 40, 20, 50]
unique = set(numbers)
print("Unique set:", unique)
print("Unique count:", len(unique))
print()

# Q22. Set Operations
print("Q22. Set Operations")
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}
print("Union:", a | b)
print("Intersection:", a & b)
print("a - b:", a - b)
print("Symmetric difference:", a ^ b)
print()

# Q23. Add and Remove
print("Q23. Add and Remove")
skills = {"Python", "SQL", "AWS"}
skills.update({"Snowflake", "Databricks"})
skills.discard("AWS")   # discard() never raises an error -> safe removal
print("Skills:", skills)
print()

# ---------------- LEVEL: INTERMEDIATE ----------------

# Q24. Common Students
print("Q24. Common Students")
python_students = {"Ali", "Sara", "Ahmed", "Zain"}
sql_students = {"Sara", "Ahmed", "Hamza", "Usman"}
print("Both courses:", python_students & sql_students)
print("Exactly one course:", python_students ^ sql_students)
print()

# Q25. Subset and Superset
print("Q25. Subset and Superset")
required_skills = {"Python", "SQL"}
candidate_skills = {"Python", "SQL", "AWS", "Snowflake"}
print("Required is subset of candidate:", required_skills.issubset(candidate_skills))
print("Candidate is superset of required:", candidate_skills.issuperset(required_skills))
print()

# Q26. Missing Numbers
print("Q26. Missing Numbers")
numbers = {1, 2, 4, 6, 8, 10}
missing = set(range(1, 11)) - numbers
print("Missing numbers:", sorted(missing))
print()

# Q27. Three-Set Analysis
print("Q27. Three-Set Analysis")
python = {"Ali", "Sara", "Ahmed", "Zain"}
sql = {"Sara", "Ahmed", "Hamza"}
aws = {"Ahmed", "Zain", "Hamza"}
all_three = python & sql & aws
python_sql_not_aws = (python & sql) - aws
at_least_two = (python & sql) | (python & aws) | (sql & aws)
print("In all three:", all_three)
print("Python and SQL only (not AWS):", python_sql_not_aws)
print("In at least two:", at_least_two)
print()

# ---------------- LEVEL: ADVANCED ----------------

# Q28. Transaction Analysis
print("Q28. Transaction Analysis")
day1 = {101, 102, 103, 104}
day2 = {103, 104, 105, 106}
day3 = {104, 106, 107, 108}
all_days = day1 & day2 & day3
at_least_two_days = (day1 & day2) | (day1 & day3) | (day2 & day3)
exactly_one_day = (day1 | day2 | day3) - at_least_two_days
print("On all days:", all_days)
print("Exactly one day:", sorted(exactly_one_day))
print("At least two days:", sorted(at_least_two_days))
print()

# Q29. Access Control
print("Q29. Access Control")
required_permissions = {"read", "write", "execute"}
user_permissions = {"read", "write", "delete"}
print("Missing permissions:", required_permissions - user_permissions)
print("Extra permissions:", user_permissions - required_permissions)
print("Fully authorized:", required_permissions <= user_permissions)
print()

# Q30. Customer Segmentation
print("Q30. Customer Segmentation")
website = {"C1", "C2", "C3", "C4", "C5"}
mobile = {"C3", "C4", "C6", "C7"}
store = {"C2", "C4", "C7", "C8"}
all_platforms = website & mobile & store
two_or_more = (website & mobile) | (website & store) | (mobile & store)
exactly_two = two_or_more - all_platforms
exactly_one = (website | mobile | store) - two_or_more
print("Exactly one platform:", sorted(exactly_one))
print("Exactly two platforms:", sorted(exactly_two))
print("All three platforms:", all_platforms)
