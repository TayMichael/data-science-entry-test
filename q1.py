def swap(x, y):
    """
    Task 1
    - Create a function that swaps the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric.
    - Print the swapped values if both x and y are numeric.
    """
    # Check that both inputs are numbers before trying to swap them.
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        return -1

    # Swap using only x and y — no third variable, no tuple unpacking.
    x = x + y
    y = x - y
    x = x - y

    # Print the swapped values.
    print(x, y)


# Task 2
# Invoke the function "swap" using the following scenarios:
print(swap("Apple", 10))
swap(9, 17)
