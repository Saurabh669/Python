# list
#list = [element1, element2, element3]

list = [1,2,3,4,5,6,7,8,101,9]
print("List:", list)

# Accessing elements in a list
print("Accessing elements by index:",  list[2])

# Lists can hold different data types
mix_list =  [1,2,3,4,"Saurabh","Shivam",True,5.7]
print("Mix_list:",mix_list)

print(type(mix_list))

# Lists are ordered collections, meaning the order of elements is preserved.
# Lists are mutable, meaning you can change their content after creation.
# You can change an element in a list by assigning a new value to its index.
mix_list[0] = "Roshan"
print("Updated Mix_list:", mix_list)

# You can add new items to a list using append() method
mix_list.append("New item")
print("mix_list after appending:", mix_list)

# You can remove items from a list using remove() method
mix_list.remove("New item")
print("mix_list after removing 'New item':", mix_list)

# You can also use the pop() method to remove an item by index
removed_item = mix_list.pop(0)  # Removes the first item
print("removed Item:",removed_item)

# You can also use the del statement to remove an item by index
del mix_list[0]  # Removes the first item
print("mix_list after deleting first item:", mix_list)

len_of_list = len(mix_list) 
print("Length_of_list:",len_of_list)

# You can sort a list using the sort() method
list.sort()
print("Sorted List:", list)

print(mix_list.clear())  # This will clear the list
print("mix_list after clearing:", mix_list)

# You can reverse a list using the reverse() method
list.reverse()
print("Reverse List:", list)

#retrive the part of the list
print(list[1:3])





