"""
Assignment 12 - Python Mixed Data Structures (Questions 41-50)
Rules followed: no loops, no comprehensions, no recursion, no map/filter/reduce,
no lambda, no hardcoded answers.
"""
from bisect import bisect_left
from itertools import compress
from operator import itemgetter

# ---------------- LEVEL: ADVANCED ----------------

# Q41. Student Performance System
print("Q41. Student Performance System")
students = [
    {"id": 1, "name": "Ali", "marks": (85, 90, 88)},
    {"id": 2, "name": "Sara", "marks": (92, 95, 91)},
    {"id": 3, "name": "Ahmed", "marks": (78, 84, 80)}
]
s0, s1, s2 = students
averages = {
    s0["name"]: round(sum(s0["marks"]) / len(s0["marks"]), 2),
    s1["name"]: round(sum(s1["marks"]) / len(s1["marks"]), 2),
    s2["name"]: round(sum(s2["marks"]) / len(s2["marks"]), 2),
}
names = (s0["name"], s1["name"], s2["name"])
unique_marks = set(s0["marks"] + s1["marks"] + s2["marks"])
print("Averages:", averages)
print("Top student:", max(averages, key=averages.get))
print("Names tuple:", names)
print("Unique marks:", sorted(unique_marks))
print()

# Q42. Employee Skills
print("Q42. Employee Skills")
employees = {
    "Ali": {"Python", "SQL", "AWS"},
    "Sara": {"Python", "Databricks", "SQL"},
    "Ahmed": {"AWS", "Snowflake", "SQL"}
}
requirement = {"Python", "SQL"}
common_skills = set.intersection(*employees.values())
ali_only = employees["Ali"] - employees["Sara"] - employees["Ahmed"]
all_skills = set.union(*employees.values())
qualified = list(compress(employees.keys(), (
    requirement <= employees["Ali"],
    requirement <= employees["Sara"],
    requirement <= employees["Ahmed"],
)))
print("Common skills:", common_skills)
print("Ali-only skills:", ali_only)
print("All team skills:", sorted(all_skills))
print("Meet Python + SQL requirement:", qualified)
print()

# Q43. Sales Data
print("Q43. Sales Data")
sales = [
    ("Laptop", 120000, 2),
    ("Mouse", 1500, 5),
    ("Keyboard", 3500, 3)
]
products, prices, quantities = zip(*sales)
revenue_by_product = {
    sales[0][0]: sales[0][1] * sales[0][2],
    sales[1][0]: sales[1][1] * sales[1][2],
    sales[2][0]: sales[2][1] * sales[2][2],
}
print("Total revenue:", sum(revenue_by_product.values()))
print("Top-revenue product:", max(revenue_by_product, key=revenue_by_product.get))
print("Name-to-revenue dict:", revenue_by_product)
print("Set of prices:", set(prices))
print()

# Q44. Customer Orders
print("Q44. Customer Orders")
customers = {
    "C101": {"name": "Ali", "orders": [1200, 2500, 1800]},
    "C102": {"name": "Sara", "orders": [3000, 4500]},
    "C103": {"name": "Ahmed", "orders": [1500, 2000, 1000]}
}
spending = {
    customers["C101"]["name"]: sum(customers["C101"]["orders"]),
    customers["C102"]["name"]: sum(customers["C102"]["orders"]),
    customers["C103"]["name"]: sum(customers["C103"]["orders"]),
}
ids_sorted = sorted(customers)
totals_by_id = (
    sum(customers[ids_sorted[0]]["orders"]),
    sum(customers[ids_sorted[1]]["orders"]),
    sum(customers[ids_sorted[2]]["orders"]),
)
print("Spending per customer:", spending)
print("Top customer:", max(spending, key=spending.get))
print("Totals in customer-ID order:", totals_by_id)
print()

# Q45. Course Enrollment
print("Q45. Course Enrollment")
courses = {
    "Python": {"Ali", "Sara", "Ahmed"},
    "SQL": {"Sara", "Ahmed", "Zain"},
    "AWS": {"Ali", "Ahmed", "Zain"}
}
py, sq, aw = courses["Python"], courses["SQL"], courses["AWS"]
all_three = py & sq & aw
at_least_two = (py & sq) | (py & aw) | (sq & aw)
exactly_two = at_least_two - all_three
exactly_one = (py | sq | aw) - at_least_two
print("Exactly two courses:", sorted(exactly_two))
print("All three courses:", all_three)
print("Exactly one course:", exactly_one)
print("Unique students:", len(py | sq | aw))
print()

# ---------------- LEVEL: EXPERT ----------------

# Q46. E-Commerce Transactions
print("Q46. E-Commerce Transactions")
transactions = [
    {"id": 101, "customer": "Ali", "items": [("Laptop", 120000, 1), ("Mouse", 1500, 2)]},
    {"id": 102, "customer": "Sara", "items": [("Keyboard", 3500, 2), ("Mouse", 1500, 1)]},
    {"id": 103, "customer": "Ali", "items": [("Monitor", 45000, 1)]}
]
t0, t1, t2 = transactions
t0_total = t0["items"][0][1] * t0["items"][0][2] + t0["items"][1][1] * t0["items"][1][2]
t1_total = t1["items"][0][1] * t1["items"][0][2] + t1["items"][1][1] * t1["items"][1][2]
t2_total = t2["items"][0][1] * t2["items"][0][2]
txn_totals = {t0["id"]: t0_total, t1["id"]: t1_total, t2["id"]: t2_total}
ali_spending = (t0_total * (t0["customer"] == "Ali")
                + t1_total * (t1["customer"] == "Ali")
                + t2_total * (t2["customer"] == "Ali"))
all_items = t0["items"] + t1["items"] + t2["items"]
unique_products = set(list(zip(*all_items))[0])
print("Total revenue:", sum(txn_totals.values()))
print("Ali's spending:", ali_spending)
largest_id = max(txn_totals, key=txn_totals.get)
print("Largest transaction: ID", largest_id, "=", txn_totals[largest_id])
print("Unique products:", sorted(unique_products))
print()

# Q47. Pipeline Monitoring
print("Q47. Pipeline Monitoring")
pipelines = {
    "pipeline_1": {"status": "success", "records": (1000, 1200, 1100)},
    "pipeline_2": {"status": "failed", "records": (800, 0, 0)},
    "pipeline_3": {"status": "success", "records": (1500, 1600, 1700)}
}
p1, p2, p3 = pipelines["pipeline_1"], pipelines["pipeline_2"], pipelines["pipeline_3"]
pipeline_totals = {
    "pipeline_1": sum(p1["records"]),
    "pipeline_2": sum(p2["records"]),
    "pipeline_3": sum(p3["records"]),
}
failed = list(compress(pipelines.keys(), (
    p1["status"] == "failed", p2["status"] == "failed", p3["status"] == "failed")))
avg_per_run = {
    "pipeline_1": round(sum(p1["records"]) / len(p1["records"]), 2),
    "pipeline_2": round(sum(p2["records"]) / len(p2["records"]), 2),
    "pipeline_3": round(sum(p3["records"]) / len(p3["records"]), 2),
}
print("Total processed records:", sum(pipeline_totals.values()))
print("Failed pipelines:", failed)
print("Largest pipeline total:", max(pipeline_totals, key=pipeline_totals.get),
      "=", max(pipeline_totals.values()))
print("Average records per run:", avg_per_run)
print()

# Q48. Banking Transactions
print("Q48. Banking Transactions")
accounts = {
    "A101": {"holder": "Ali", "transactions": [5000, -2000, 3000, -1000]},
    "A102": {"holder": "Sara", "transactions": [10000, -3000, -2000]},
    "A103": {"holder": "Ahmed", "transactions": [7000, -1500, 2500]}
}
a1, a2, a3 = accounts["A101"], accounts["A102"], accounts["A103"]
balances = {
    a1["holder"]: sum(a1["transactions"]),
    a2["holder"]: sum(a2["transactions"]),
    a3["holder"]: sum(a3["transactions"]),
}
all_txns = sorted(a1["transactions"] + a2["transactions"] + a3["transactions"])
split = bisect_left(all_txns, 0)          # everything before this index is negative
total_withdrawals = -sum(all_txns[:split])
largest_deposit = all_txns[-1]
print("Final balances:", balances)
print("Highest balance:", max(balances, key=balances.get), "=", max(balances.values()))
print("Total withdrawals:", total_withdrawals)
print("Largest single deposit:", largest_deposit)
print()

# Q49. Product Recommendations
print("Q49. Product Recommendations")
users = {
    "Ali": {"purchased": {"Laptop", "Mouse"}, "wishlist": {"Keyboard", "Monitor", "Mouse"}},
    "Sara": {"purchased": {"Keyboard", "Monitor"}, "wishlist": {"Laptop", "Mouse"}},
    "Ahmed": {"purchased": {"Laptop", "Keyboard"}, "wishlist": {"Monitor", "Headphones"}}
}
ap, sp, hp = users["Ali"]["purchased"], users["Sara"]["purchased"], users["Ahmed"]["purchased"]
aw_, sw, hw = users["Ali"]["wishlist"], users["Sara"]["wishlist"], users["Ahmed"]["wishlist"]
bought_by_two = (ap & sp) | (ap & hp) | (sp & hp)
ali_wish_not_bought = aw_ - ap
shared_wishlist = (aw_ & sw) | (aw_ & hw) | (sw & hw)
all_products = ap | sp | hp | aw_ | sw | hw
print("Bought by at least two users:", sorted(bought_by_two))
print("Ali's wishlist minus purchases:", sorted(ali_wish_not_bought))
print("Shared wishlist products:", sorted(shared_wishlist))
print("All products:", sorted(all_products))
print()

# Q50. Final Company Analysis
print("Q50. Final Company Analysis")
company = {
    "departments": {
        "Engineering": {
            "employees": [
                ("Ali", 120000, {"Python", "AWS", "SQL"}),
                ("Sara", 150000, {"Python", "Databricks", "SQL"})
            ],
            "budget": 500000
        },
        "Analytics": {
            "employees": [
                ("Ahmed", 100000, {"SQL", "Power BI"}),
                ("Zain", 130000, {"Python", "SQL", "Tableau"})
            ],
            "budget": 400000
        }
    }
}
eng = company["departments"]["Engineering"]
ana = company["departments"]["Analytics"]
eng_names, eng_salaries, eng_skills = zip(*eng["employees"])
ana_names, ana_salaries, ana_skills = zip(*ana["employees"])

# 1. Payroll per department
payroll = {"Engineering": sum(eng_salaries), "Analytics": sum(ana_salaries)}
print("1. Payroll per department:", payroll)
# 2. Company payroll
company_payroll = sum(payroll.values())
print("2. Company payroll:", company_payroll)
# 3. Highest-paid employee
all_employees = eng["employees"] + ana["employees"]
top = max(all_employees, key=itemgetter(1))
print("3. Highest-paid employee:", top[0], "=", top[1])
# 4. Skills shared by all
print("4. Skills shared by all:", set.intersection(*eng_skills, *ana_skills))
# 5. Engineering-only skills
print("5. Engineering-only skills:", set.union(*eng_skills) - set.union(*ana_skills))
# 6. Remaining budget per department
remaining = {"Engineering": eng["budget"] - payroll["Engineering"],
             "Analytics": ana["budget"] - payroll["Analytics"]}
print("6. Remaining budget:", remaining)
# 7. Department with higher average salary
avg_salary = {"Engineering": payroll["Engineering"] / len(eng_salaries),
              "Analytics": payroll["Analytics"] / len(ana_salaries)}
print("7. Higher average salary:", max(avg_salary, key=avg_salary.get), avg_salary)
# 8. Name-to-salary dictionary
name_salary = dict(zip(eng_names + ana_names, eng_salaries + ana_salaries))
print("8. Name-to-salary:", name_salary)
# 9. All unique skills
print("9. All unique skills:", sorted(set.union(*eng_skills, *ana_skills)))
# 10. Is combined budget sufficient?
combined_budget = eng["budget"] + ana["budget"]
print("10. Combined budget", combined_budget, "sufficient for payroll", company_payroll,
      ":", combined_budget >= company_payroll)
