"""
Problem 5: Dictionaries and List of Dictionaries

Topics Covered:
- Dictionary access
- Filtering dictionaries
- COUNT
- SUM
- AVG
- MAX
- MIN
- GROUP BY COUNT
- GROUP BY SUM
- GROUP BY AVG

SQL Concepts:
- WHERE
- COUNT(*)
- SUM()
- AVG()
- GROUP BY
"""

# ==========================================================
# Dataset
# ==========================================================

employees = [
    {"name": "Alice", "department": "IT", "salary": 90000},
    {"name": "Bob", "department": "HR", "salary": 70000},
    {"name": "Carol", "department": "Finance", "salary": 85000},
    {"name": "David", "department": "IT", "salary": 95000}
]

# ==========================================================
# Example 1: COUNT Employees in IT Department
# SQL:
# SELECT COUNT(*)
# FROM employees
# WHERE department='IT';
# ==========================================================

count = 0

for employee in employees:
    if employee["department"] == "IT":
        count += 1

print(f"IT Employee Count: {count}")

# ==========================================================
# Example 2: SUM Salary of IT Employees
# SQL:
# SELECT SUM(salary)
# FROM employees
# WHERE department='IT';
# ==========================================================

total_salary = 0

for employee in employees:
    if employee["department"] == "IT":
        total_salary += employee["salary"]

print(f"Total IT Salary: {total_salary}")

# ==========================================================
# Example 3: Filter High Salary IT Employees
# SQL:
# SELECT name
# FROM employees
# WHERE salary > 85000
# AND department='IT';
# ==========================================================

high_salary_employees = [
    employee["name"]
    for employee in employees
    if employee["salary"] > 85000
    and employee["department"] == "IT"
]

print(f"High Salary IT Employees: {high_salary_employees}")

# ==========================================================
# Example 4: Average Salary
# SQL:
# SELECT AVG(salary)
# FROM employees;
# ==========================================================

employee_count = 0
employee_salary = 0

for employee in employees:
    employee_count += 1
    employee_salary += employee["salary"]

average_salary = employee_salary / employee_count

print(f"Average Salary: {average_salary:.2f}")

# ==========================================================
# Example 5: Highest Salary
# SQL:
# SELECT MAX(salary)
# FROM employees;
# ==========================================================

highest_salary = employees[0]["salary"]

for employee in employees:
    if employee["salary"] > highest_salary:
        highest_salary = employee["salary"]

print(f"Highest Salary: {highest_salary}")

# ==========================================================
# Example 6: Lowest Paid Employee
# SQL:
# SELECT *
# FROM employees
# ORDER BY salary ASC
# LIMIT 1;
# ==========================================================

lowest_employee = employees[0]

for employee in employees:
    if employee["salary"] < lowest_employee["salary"]:
        lowest_employee = employee

print(
    f"Lowest Paid Employee: "
    f"{lowest_employee['name']} "
    f"(${lowest_employee['salary']})"
)

# ==========================================================
# Example 7: GROUP BY COUNT (Long Version)
# SQL:
# SELECT department,
# COUNT(*)
# FROM employees
# GROUP BY department;
# ==========================================================

department_count = {}

for employee in employees:

    department = employee["department"]

    if department in department_count:
        department_count[department] += 1
    else:
        department_count[department] = 1

print(f"Department Count: {department_count}")

# ==========================================================
# Example 8: GROUP BY COUNT (.get())
# ==========================================================

department_count = {}

for employee in employees:

    department = employee["department"]

    department_count[department] = (
        department_count.get(department, 0) + 1
    )

print(f"Department Count (.get): {department_count}")

# ==========================================================
# Example 9: GROUP BY SUM
# SQL:
# SELECT department,
# SUM(salary)
# FROM employees
# GROUP BY department;
# ==========================================================

department_salary = {}

for employee in employees:

    department = employee["department"]
    salary = employee["salary"]

    department_salary[department] = (
        department_salary.get(department, 0)
        + salary
    )

print(f"Department Salary: {department_salary}")

# ==========================================================
# Example 10: GROUP BY SUM (Long Version)
# ==========================================================

department_salary = {}

for employee in employees:

    department = employee["department"]
    salary = employee["salary"]

    if department in department_salary:
        department_salary[department] += salary
    else:
        department_salary[department] = salary

print(f"Department Salary (Long): {department_salary}")

# ==========================================================
# Example 11: GROUP BY AVG
# SQL:
# SELECT department,
# AVG(salary)
# FROM employees
# GROUP BY department;
# ==========================================================

department_salary = {}
department_count = {}

for employee in employees:

    department = employee["department"]
    salary = employee["salary"]

    department_salary[department] = (
        department_salary.get(department, 0)
        + salary
    )

    department_count[department] = (
        department_count.get(department, 0)
        + 1
    )

department_average = {}

for department in department_salary:

    department_average[department] = (
        department_salary[department]
        / department_count[department]
    )

print(f"Department Average Salary: {department_average}")