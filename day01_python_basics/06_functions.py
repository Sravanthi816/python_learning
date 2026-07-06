"""
Python Functions - Practice Exercises

Author: Sravanthi Gulla

Description:
This file contains practice exercises for learning Python functions.
Topics covered:
- Defining functions
- Parameters and arguments
- Return values
- Default arguments
- Keyword arguments
- Boolean functions
- Functions with lists
- Mathematical calculations
"""

# ---------------------------------------------------------
# 1. Greeting Function
# ---------------------------------------------------------

def greet(name):
    """Return a greeting message for the given name."""
    return f"Hello, {name}!"


print(greet("Alice"))


# ---------------------------------------------------------
# 2. Add Two Numbers
# ---------------------------------------------------------

def add_numbers(x, y):
    """Return the sum of two numbers."""
    return x + y


print(add_numbers(10, 20))


# ---------------------------------------------------------
# 3. Multiply Two Numbers
# ---------------------------------------------------------

def multiply_numbers(x, y):
    """Return the product of two numbers."""
    return x * y


result = multiply_numbers(5, 4)
print(result)


# ---------------------------------------------------------
# 4. Difference Between print() and return()
# ---------------------------------------------------------

def add_using_print(x, y):
    """Print the sum instead of returning it."""
    print(x + y)


result = add_using_print(3, 4)

print(result)          # None


def add_using_return(x, y):
    """Return the sum."""
    return x + y


result = add_using_return(3, 4)

print(result)
print(result + 10)


# ---------------------------------------------------------
# 5. Default Parameter
# ---------------------------------------------------------

def greet_user(name="Guest"):
    """Return a greeting. Uses 'Guest' if no name is provided."""
    return f"Hello, {name}!"


print(greet_user("Sravanthi"))
print(greet_user())


# ---------------------------------------------------------
# 6. Square of a Number
# ---------------------------------------------------------

def square(number):
    """Return the square of a number."""
    return number ** 2


print(square(4))
print(square(-3))


# ---------------------------------------------------------
# 7. Check Even Number
# ---------------------------------------------------------

def is_even(number):
    """Return True if the number is even; otherwise False."""
    return number % 2 == 0


print(is_even(4))
print(is_even(7))


# ---------------------------------------------------------
# 8. Simple Interest
# ---------------------------------------------------------

def simple_interest(principal, rate=5, time=1):
    """
    Calculate simple interest.

    Formula:
        (Principal × Rate × Time) / 100
    """
    interest = principal * rate * time / 100
    return interest


print(simple_interest(1000))
print(simple_interest(1000, 10, 2))


# ---------------------------------------------------------
# 9. Full Name
# ---------------------------------------------------------

def full_name(first_name, last_name):
    """Return the full name."""
    return f"{first_name} {last_name}"


print(full_name(first_name="Sravanthi", last_name="Kumar"))
print(full_name(last_name="Kumar", first_name="Sravanthi"))


# ---------------------------------------------------------
# 10. Maximum of Three Numbers
# ---------------------------------------------------------

def max_of_three(a, b, c):
    """Return the largest of three numbers."""
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


print(max_of_three(3, 7, 2))
print(max_of_three(10, 10, 8))
print(max_of_three(5, 5, 5))


# ---------------------------------------------------------
# 11. Sum of a List
# ---------------------------------------------------------

def sum_list(numbers):
    """Return the sum of all elements in a list."""
    total = 0

    for number in numbers:
        total += number

    return total


print(sum_list([1, 2, 3, 4]))
print(sum_list([]))


# ---------------------------------------------------------
# 12. Average of a List
# ---------------------------------------------------------

def average(numbers):
    """Return the average of a list. Returns 0 for an empty list."""
    if len(numbers) == 0:
        return 0

    total = 0

    for number in numbers:
        total += number

    return total / len(numbers)


print(average([10, 20, 30]))
print(average([]))


# ---------------------------------------------------------
# 13. Count Numbers Above a Threshold
# ---------------------------------------------------------

def count_above(numbers, threshold):
    """Count how many numbers are greater than the threshold."""
    count = 0

    for number in numbers:
        if number > threshold:
            count += 1

    return count


print(count_above([10, 25, 30, 5], 15))
print(count_above([1, 2, 3], 100))


# ---------------------------------------------------------
# 14. Filter Numbers Greater Than a Limit
# ---------------------------------------------------------

def filter_greater_than(numbers, limit):
    """Return a list containing numbers greater than the limit."""
    filtered_numbers = []

    for number in numbers:
        if number > limit:
            filtered_numbers.append(number)

    return filtered_numbers


print(filter_greater_than([5, 12, 8, 20, 3], 10))

# ---------------------------------------------------------

# 15. Find the Minimum and Maximum Values

# ---------------------------------------------------------

def min_max(numbers):

    """

    Return the minimum and maximum values from a list.

    Args:

        numbers (list): A list of numbers.

    Returns:

        tuple:

            (minimum, maximum) if the list is not empty.

            (None, None) if the list is empty.

    """

    if not numbers:

        return None, None

    min_value = max_value = numbers[0]

    for number in numbers[1:]:

        if number < min_value:

            min_value = number

        elif number > max_value:

            max_value = number

    return min_value, max_value

numbers = [4, 1, 9, 2]

print("Minimum and Maximum Values")

print(min_max(numbers))

print(min_max([]))

# ---------------------------------------------------------

# 16. Variable Scope (Global Variable Example)

# ---------------------------------------------------------

# NOTE:

# This example demonstrates the use of the 'global' keyword.

# In real-world applications, modifying global variables is generally

# discouraged. Passing values as function arguments is usually preferred.

count = 10

def update_count():

    """

    Increment the global variable 'count' by 1.

    Returns:

        int: The updated value of count.

    """

    global count

    count += 1

    return count

print("\nGlobal Variable Example")

print(update_count())

print(update_count())

print(update_count())

# ---------------------------------------------------------

# 17. Flexible Number of Arguments (*args)

# ---------------------------------------------------------

def total_sum(*args):

    """

    Return the sum of all positional arguments.

    Args:

        *args: Any number of numeric arguments.

    Returns:

        int or float: Sum of all arguments.

    """

    total = 0

    for number in args:

        total += number

    return total

print("\nUsing *args")

print(total_sum(1, 2, 3))

print(total_sum(5, 10, 15))

print(total_sum())

print(total_sum(100))

print(total_sum(10, 20, 30, 40, 50))