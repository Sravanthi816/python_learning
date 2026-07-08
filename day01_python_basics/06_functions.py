# """
# Python Functions - Practice Exercises

# Author: Sravanthi Gulla

# Description:
# This file contains practice exercises for learning Python functions.
# Topics covered:
# - Defining functions
# - Parameters and arguments
# - Return values
# - Default arguments
# - Keyword arguments
# - Boolean functions
# - Functions with lists
# - Mathematical calculations
# """

# # ---------------------------------------------------------
# # 1. Greeting Function
# # ---------------------------------------------------------

# def greet(name):
#     """Return a greeting message for the given name."""
#     return f"Hello, {name}!"


# print(greet("Alice"))


# # ---------------------------------------------------------
# # 2. Add Two Numbers
# # ---------------------------------------------------------

# def add_numbers(x, y):
#     """Return the sum of two numbers."""
#     return x + y


# print(add_numbers(10, 20))


# # ---------------------------------------------------------
# # 3. Multiply Two Numbers
# # ---------------------------------------------------------

# def multiply_numbers(x, y):
#     """Return the product of two numbers."""
#     return x * y


# result = multiply_numbers(5, 4)
# print(result)


# # ---------------------------------------------------------
# # 4. Difference Between print() and return()
# # ---------------------------------------------------------

# def add_using_print(x, y):
#     """Print the sum instead of returning it."""
#     print(x + y)


# result = add_using_print(3, 4)

# print(result)          # None


# def add_using_return(x, y):
#     """Return the sum."""
#     return x + y


# result = add_using_return(3, 4)

# print(result)
# print(result + 10)


# # ---------------------------------------------------------
# # 5. Default Parameter
# # ---------------------------------------------------------

# def greet_user(name="Guest"):
#     """Return a greeting. Uses 'Guest' if no name is provided."""
#     return f"Hello, {name}!"


# print(greet_user("Sravanthi"))
# print(greet_user())


# # ---------------------------------------------------------
# # 6. Square of a Number
# # ---------------------------------------------------------

# def square(number):
#     """Return the square of a number."""
#     return number ** 2


# print(square(4))
# print(square(-3))


# # ---------------------------------------------------------
# # 7. Check Even Number
# # ---------------------------------------------------------

# def is_even(number):
#     """Return True if the number is even; otherwise False."""
#     return number % 2 == 0


# print(is_even(4))
# print(is_even(7))


# # ---------------------------------------------------------
# # 8. Simple Interest
# # ---------------------------------------------------------

# def simple_interest(principal, rate=5, time=1):
#     """
#     Calculate simple interest.

#     Formula:
#         (Principal × Rate × Time) / 100
#     """
#     interest = principal * rate * time / 100
#     return interest


# print(simple_interest(1000))
# print(simple_interest(1000, 10, 2))


# # ---------------------------------------------------------
# # 9. Full Name
# # ---------------------------------------------------------

# def full_name(first_name, last_name):
#     """Return the full name."""
#     return f"{first_name} {last_name}"


# print(full_name(first_name="Sravanthi", last_name="Kumar"))
# print(full_name(last_name="Kumar", first_name="Sravanthi"))


# # ---------------------------------------------------------
# # 10. Maximum of Three Numbers
# # ---------------------------------------------------------

# def max_of_three(a, b, c):
#     """Return the largest of three numbers."""
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c


# print(max_of_three(3, 7, 2))
# print(max_of_three(10, 10, 8))
# print(max_of_three(5, 5, 5))


# # ---------------------------------------------------------
# # 11. Sum of a List
# # ---------------------------------------------------------

# def sum_list(numbers):
#     """Return the sum of all elements in a list."""
#     total = 0

#     for number in numbers:
#         total += number

#     return total


# print(sum_list([1, 2, 3, 4]))
# print(sum_list([]))


# # ---------------------------------------------------------
# # 12. Average of a List
# # ---------------------------------------------------------

# def average(numbers):
#     """Return the average of a list. Returns 0 for an empty list."""
#     if len(numbers) == 0:
#         return 0

#     total = 0

#     for number in numbers:
#         total += number

#     return total / len(numbers)


# print(average([10, 20, 30]))
# print(average([]))


# # ---------------------------------------------------------
# # 13. Count Numbers Above a Threshold
# # ---------------------------------------------------------

# def count_above(numbers, threshold):
#     """Count how many numbers are greater than the threshold."""
#     count = 0

#     for number in numbers:
#         if number > threshold:
#             count += 1

#     return count


# print(count_above([10, 25, 30, 5], 15))
# print(count_above([1, 2, 3], 100))


# # ---------------------------------------------------------
# # 14. Filter Numbers Greater Than a Limit
# # ---------------------------------------------------------

# def filter_greater_than(numbers, limit):
#     """Return a list containing numbers greater than the limit."""
#     filtered_numbers = []

#     for number in numbers:
#         if number > limit:
#             filtered_numbers.append(number)

#     return filtered_numbers


# print(filter_greater_than([5, 12, 8, 20, 3], 10))

# # ---------------------------------------------------------

# # 15. Find the Minimum and Maximum Values

# # ---------------------------------------------------------

# def min_max(numbers):

#     """

#     Return the minimum and maximum values from a list.

#     Args:

#         numbers (list): A list of numbers.

#     Returns:

#         tuple:

#             (minimum, maximum) if the list is not empty.

#             (None, None) if the list is empty.

#     """

#     if not numbers:

#         return None, None

#     min_value = max_value = numbers[0]

#     for number in numbers[1:]:

#         if number < min_value:

#             min_value = number

#         elif number > max_value:

#             max_value = number

#     return min_value, max_value

# numbers = [4, 1, 9, 2]

# print("Minimum and Maximum Values")

# print(min_max(numbers))

# print(min_max([]))

# # ---------------------------------------------------------

# # 16. Variable Scope (Global Variable Example)

# # ---------------------------------------------------------

# # NOTE:

# # This example demonstrates the use of the 'global' keyword.

# # In real-world applications, modifying global variables is generally

# # discouraged. Passing values as function arguments is usually preferred.

# count = 10

# def update_count():

#     """

#     Increment the global variable 'count' by 1.

#     Returns:

#         int: The updated value of count.

#     """

#     global count

#     count += 1

#     return count

# print("\nGlobal Variable Example")

# print(update_count())

# print(update_count())

# print(update_count())

# # ---------------------------------------------------------

# # 17. Flexible Number of Arguments (*args)

# # ---------------------------------------------------------

# def total_sum(*args):

#     """

#     Return the sum of all positional arguments.

#     Args:

#         *args: Any number of numeric arguments.

#     Returns:

#         int or float: Sum of all arguments.

#     """

#     total = 0

#     for number in args:

#         total += number

#     return total

# print("\nUsing *args")

# print(total_sum(1, 2, 3))

# print(total_sum(5, 10, 15))

# print(total_sum())

# print(total_sum(100))

# print(total_sum(10, 20, 30, 40, 50))

# """

# Python Functions - *args and **kwargs Practice

# Author: Sravanthi Gulla

# Description:

# This file demonstrates how to use:

# - **kwargs

# - *args and **kwargs together

# - Dictionary creation

# - Dynamic function arguments

# - Building configuration strings

# """

# # ---------------------------------------------------------

# # 18. Display Configuration using **kwargs

# # ---------------------------------------------------------

# def show_config(**kwargs):

#     """

#     Print all configuration settings passed as keyword arguments.

#     Args:

#         **kwargs: Any number of keyword arguments.

#     """

#     print("Configuration Settings")

#     for key, value in kwargs.items():

#         print(f"{key}: {value}")

# show_config(

#     host="localhost",

#     port=5432,

#     timeout=30

# )

# # ---------------------------------------------------------

# # 19. Count Keyword Arguments

# # ---------------------------------------------------------

# def count_kwargs(**kwargs):

#     """

#     Return the number of keyword arguments received.

#     Args:

#         **kwargs: Any number of keyword arguments.

#     Returns:

#         int: Number of keyword arguments.

#     """

#     return len(kwargs)

# print("\nCount Keyword Arguments")

# print(count_kwargs(a=1, b=2, c=3))

# print(count_kwargs())

# # ---------------------------------------------------------

# # 20. Build Database Connection String

# # ---------------------------------------------------------

# def build_connection_string(**kwargs):

#     """

#     Build a database connection string from keyword arguments.

#     Example:

#         host=localhost;port=5432;dbname=mydb

#     """

#     pairs = []

#     for key, value in kwargs.items():

#         pairs.append(f"{key}={value}")

#     connection_string = ";".join(pairs)

#     return connection_string

# print("\nConnection Strings")

# config1 = build_connection_string(

#     host="localhost",

#     port=5432,

#     dbname="mydb"

# )

# print(config1)

# config2 = build_connection_string(

#     host="10.0.0.5",

#     user="admin",

#     sslmode="require",

#     timeout=60

# )

# print(config2)

# # ---------------------------------------------------------

# # 21. Employee Record using *args and **kwargs

# # ---------------------------------------------------------

# def employee_record(name, *skills, **attributes):

#     """

#     Create an employee record.

#     Args:

#         name (str):

#             Employee name.

#         *skills:

#             Employee skills.

#         **attributes:

#             Additional employee information.

#     Returns:

#         dict: Employee record.

#     """

#     return {

#         "name": name,

#         "skills": skills,

#         "attributes": attributes,

#     }

# employee = employee_record(

#     "Sravanthi",

#     "Python",

#     "SQL",

#     "Cloud",

#     department="Data",

#     salary=50000

# )

# print("\nEmployee Record")

# print(employee)

# #---------------------------------------------------------
# # Write a lambda that adds two numbers, assign it to add, and test add(3, 4).
# #---------------------------------------------------------

# square = lambda x:pow(x,3)
# print(square(6 ))

# numbers= [5,2,8,1]


# employees = [

#     {"name":"John","age":30},

#     {"name":"Alice","age":25},

#     {"name":"Bob","age":40}

# ]

# Sorted_values = sorted(employees, key = lambda x:x["name"])
# Sorted_values1 = sorted(employees, key = lambda x:x["age"])

# print(Sorted_values)
# print(Sorted_values1)


# students = [

#     ("Alice",90),

#     ("Bob",90),

#     ("Charlie",85),

#     ("David",95)

# ]

# sorted_names= sorted(students, key=lambda x:x[0])
# sorted_scores= sorted(students, key=lambda x:x[1])

# print(sorted_names)
# print(sorted_scores)

# employees = [
#     {
#         "name":"John",
#         "salary":5000
#     },
#     {
#         "name":"Alice",
#         "salary":7000
#     },
#     {
#         "name":"Bob",
#         "salary":6000
#     }
# ]

# sorted_employees = sorted(employees, key=lambda x: x["salary"])
# sorted_name = sorted(employees, key=lambda x: x["name"])

# print(sorted_employees)
# print(sorted_name)

employees1= [('Shravanthi', 65000), ('Kumar', 45000), ('ARavi', 60000), ]

sorted_values= sorted(employees1 , key= lambda x:x[1])
print(sorted_values)

sorted_names= sorted(employees1, key= lambda x:x[0])
print(sorted_names)

filted_salary = list(filter(lambda x: x[1] > 50000, employees1))
print((filted_salary))

sorted_mapping= list(map(lambda x:x[0], employees1))
sorted_mapping2= list(map(lambda x:x[1], employees1))

print(sorted_mapping)
print(sorted(sorted_mapping2))

# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# evens = filter(lambda x: x % 2 == 0, numbers)
# print((list(evens)))   # [2, 4, 6, 8]