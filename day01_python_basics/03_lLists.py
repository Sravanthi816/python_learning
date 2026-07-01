"""
Problem 3: Lists

Topics Covered:
- Creating lists
- List indexing
- Negative indexing
- List slicing
- Updating lists
- Appending elements
- Iterating through lists
- zip()
- enumerate()
- Finding max and min
- Counting occurrences
- Searching
- Sorting
- List comprehensions
- Nested list comprehensions
- Lists of dictionaries
"""

from collections import Counter

# ==========================================================
# Example 1: Basic List Operations
# ==========================================================

users = ["alice", "bob", "carol", "dave"]

print(f"First User: {users[0]}")
print(f"Last User: {users[-1]}")
print(f"Total Users: {len(users)}")

# ==========================================================
# Example 2: Using zip()
# ==========================================================

access_levels = [2, 3, 1, 4]

print("\nUsers and Access Levels")

for user, level in zip(users, access_levels):
    print(f"User: {user}, Access Level: {level}")

# ==========================================================
# Example 3: Filter Admin Users
# ==========================================================

admin_users = []

for user, level in zip(users, access_levels):
    if level >= 4:
        admin_users.append(user)

print(f"\nAdmin Users: {admin_users}")

# ==========================================================
# Example 4: Iterate Through a List
# ==========================================================

employees = ["Alice", "Bob", "Charlie", "David", "Emma"]

print("\nEmployee List")

for index, employee in enumerate(employees, start=1):
    print(f"{index}. {employee}")

# ==========================================================
# Example 5: Update and Append
# ==========================================================

employees[2] = "Pradeep"
employees.append("Sravanthi")

print(f"\nUpdated Employees: {employees}")

# ==========================================================
# Example 6: List Slicing
# ==========================================================

print(f"\nAlternate Users: {employees[::2]}")
print(f"Reverse Order: {employees[::-1]}")

reversed_users = list(reversed(employees))
print(f"Using reversed(): {reversed_users}")

# ==========================================================
# Example 7: Maximum and Minimum
# ==========================================================

attempts = [3, 0, 5, 1, 7, 2]

highest_attempt = max(attempts)
lowest_attempt = min(attempts)

print(f"\nHighest Attempt: {highest_attempt}")
print(f"Lowest Attempt: {lowest_attempt}")

# ==========================================================
# Example 8: Count Occurrences
# ==========================================================

roles = ["admin", "user", "user", "guest", "admin"]

admin_count = roles.count("admin")

print(f"\n'admin' appears {admin_count} times.")

# ==========================================================
# Example 9: List Comprehension
# ==========================================================

usernames = ["alice", "bob", "carol"]

users_upper = [user.upper() for user in usernames]

print(f"\nUppercase Usernames: {users_upper}")

# ==========================================================
# Example 10: Filtering with List Comprehension
# ==========================================================

scores = [55, 90, 42, 78, 61, 88]

passing_scores = [score for score in scores if score > 60]

print(f"Passing Scores: {passing_scores}")

# ==========================================================
# Example 11: Sorting
# ==========================================================

users = ["dave", "alice", "carol", "bob"]

sorted_users = sorted(users)

print(f"\nSorted (new list): {sorted_users}")

users.sort()

print(f"Sorted (in-place): {users}")

# ==========================================================
# Example 12: Sort Tuples
# ==========================================================

logins = [
    ("bob", 3),
    ("alice", 7),
    ("carol", 1)
]

sorted_logins = sorted(
    logins,
    key=lambda item: item[1],
    reverse=True
)

print(f"\nSorted Logins: {sorted_logins}")

# ==========================================================
# Example 13: Flatten a Matrix
# ==========================================================

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flat_matrix = [number for row in matrix for number in row]

print(f"\nFlattened Matrix: {flat_matrix}")

# Traditional nested loop

flat_matrix_loop = []

for row in matrix:
    for number in row:
        flat_matrix_loop.append(number)

print(f"Flattened Matrix (Loop): {flat_matrix_loop}")

# ==========================================================
# Example 14: List of Dictionaries
# ==========================================================

team = [
    {"name": "alice", "department": "IT", "access_level": 5},
    {"name": "bob", "department": "HR", "access_level": 2},
    {"name": "carol", "department": "IT", "access_level": 4},
    {"name": "dave", "department": "Finance", "access_level": 3},
]

# SQL:
# SELECT name FROM team WHERE department='IT';

it_team = [
    member["name"]
    for member in team
    if member["department"] == "IT"
]

print(f"\nIT Team: {it_team}")

# ==========================================================
# Example 15: GROUP BY COUNT
# ==========================================================

department_count = Counter(
    member["department"]
    for member in team
)

print(f"\nDepartment Count (Counter): {department_count}")

department_counts = {}

for member in team:
    department = member["department"]
    department_counts[department] = (
        department_counts.get(department, 0) + 1
    )

print(f"Department Count (Dictionary): {department_counts}")