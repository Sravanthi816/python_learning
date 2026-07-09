# error_handling.py
# Practice examples for handling different Python exceptions


# Example 1: Handling ZeroDivisionError
def safe_divide(a, b):
    try:
        # Try performing division
        result = a / b
        return result

    except ZeroDivisionError:
        # This error occurs when denominator is zero
        return "You can't divide by zero"

    except ValueError as e:
        # This handles invalid value conversion errors
        return f"Error: {e}"


# Taking input from user
a = int(input("Enter the numerator: "))
b = int(input("Enter the denominator: "))

print(safe_divide(a, b))


# Example 2: Handling IndexError
def safe_get(lst, index):
    try:
        # Try accessing the list element using index
        result = lst[index]
        return result

    except IndexError:
        # Happens when index does not exist in the list
        return "Index out of range"


print(safe_get([1, 2, 3], 1))
print(safe_get([1, 2, 3], 10))


# Example 3: Handling KeyError
def safe_get_dict(d, key):
    try:
        # Try retrieving value using dictionary key
        result = d[key]
        return result

    except KeyError:
        # Happens when the key is missing in dictionary
        return f"Key '{key}' not found"


print(safe_get_dict({"a": 1, "b": 2}, "a"))
print(safe_get_dict({"a": 1, "b": 2}, "z"))


# Example 4: Processing a list with multiple data types
def process_numbers(items):
    processed_list = []

    for i in items:
        try:
            # Convert each item to integer and multiply by 2
            j = int(i) * 2
            processed_list.append(j)

        except (ValueError, TypeError):
            # Handles invalid conversions like "abc" or None
            print(f"Cannot process value: {i}")

    return processed_list


print(process_numbers([2, "4", "abc", 6, None]))