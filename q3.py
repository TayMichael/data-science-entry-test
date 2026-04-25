def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    # Return -1 if dct is not a dictionary.
    if not isinstance(dct, dict):
        return -1

    # If the key already exists, print the original value before updating it.
    if key in dct:
        print(dct[key])

    # Add a new key-value pair, or update the existing key.
    dct[key] = value

    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
print(update_dictionary({}, "name", "Alice"))
print(update_dictionary({"age": 25}, "age", 26))
