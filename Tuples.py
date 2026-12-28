#tuples
# Tuples are immutable sequences in Python.
# They are defined using parentheses ().
# Tuples can hold a collection of items, which can be of different data types.
#tuple = (element1, element2, element3, ...)

items = (1,2,3,4,5,6)
print("Items :",items)

# Accessing elements in a tuple
print("Accessing items by element:",items[2])

# Tuples can hold different data types
mixed_tuple = (1, "Hello", 3.14, True)
print("Mixed Tuple:", mixed_tuple)

# Tuples are immutable, meaning you cannot change their content after creation.
# mixed_tuple[0] = 10  # This will raise a TypeError

# However, you can create a new tuple by concatenating or slicing existing tuples.
items_2= ( 6,7)
new_tuple = items + items_2
print("New Tuple:", new_tuple)

# You can also create a tuple with a single element, but you need to include a comma.
single_element_tuple = (23,)  # Note the comma
print("Single element tuple:",single_element_tuple)

print(type(single_element_tuple))  # This will show <class 'int'>, not a tuple
print(type(new_tuple))  # This will show <class 'tuple'>

