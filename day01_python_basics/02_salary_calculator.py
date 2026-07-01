"""
Problem 2: Salary Calculator

Topics Covered:
- User input
- Type conversion
- Arithmetic operators
- Variables
- Formatted output (f-strings)
"""

# -----------------------------------
# Example: Weekly Salary Calculator
# -----------------------------------

# Get user input
hourly_rate = float(input("Enter hourly rate ($): "))
hours_worked = float(input("Enter hours worked: "))
tax_rate = float(input("Enter tax rate (e.g., 0.20 for 20%): "))

# -----------------------------------
# Calculate salary details
# -----------------------------------

# Gross salary before tax
gross_salary = hourly_rate * hours_worked

# Total tax amount
tax_amount = gross_salary * tax_rate

# Final salary after tax deduction
net_salary = gross_salary - tax_amount

# -----------------------------------
# Display Results
# -----------------------------------

print("\n------ Salary Summary ------")
print(f"Hourly Rate   : ${hourly_rate:.2f}")
print(f"Hours Worked  : {hours_worked:.1f}")
print(f"Gross Salary  : ${gross_salary:.2f}")
print(f"Tax Amount    : ${tax_amount:.2f}")
print(f"Net Salary    : ${net_salary:.2f}")
print("----------------------------")