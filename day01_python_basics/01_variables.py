"""
Problem 1: Variables

Topics Covered:
- Variables
- User input
- Type conversion
- String slicing
- len()
- f-strings
"""

# -----------------------------------
# Example 1: User Input
# -----------------------------------

username = input("Enter username: ")
login_count = int(input("Enter login count: "))
is_active = input("Enter active status (True/False): ")
access_level = int(input("Enter access level: "))
password = input("Enter password: ")

calculated_access_level = access_level + 2

print(f"Username: {username}")
print(f"Login Count: {login_count}")
print(f"Is Active: {is_active}")
print(f"Access Level: {access_level}")
print(f"Password Length: {len(password)}")
print(f"First 4 Characters: {password[:4]}")
print(f"Calculated Access Level: {calculated_access_level}")

# -----------------------------------
# Example 2: Variables and f-strings
# -----------------------------------

name = "Sravanthi"
age = 28
software_engineer = False
city = "Vancouver"

print(
    f"Name: {name}, "
    f"Age: {age}, "
    f"Software Engineer: {software_engineer}, "
    f"City: {city}"
)