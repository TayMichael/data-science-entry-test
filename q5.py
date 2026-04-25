def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    # Return False if either input is not numeric.
    if not isinstance(num, (int, float)) or not isinstance(divisor, (int, float)):
        return False

    # Division by zero is not allowed, so return False.
    if divisor == 0:
        return False

    # The number is divisible if there is no remainder.
    return num % divisor == 0


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
print(check_divisibility(10, 2))
print(check_divisibility(7, 3))
