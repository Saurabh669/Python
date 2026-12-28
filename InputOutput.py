# This script demonstrates how to take user input and print it back to the console.
# input() is a built-in function that waits for user input.

user_input =input("Enter something : ")
print("you entered :", user_input)

# The input function captures user input as a string.
# If you want to convert the input to a different type, you can use type conversion functions

print(type(user_input))



# For example, to convert the input to an integer:
# int(), float(), or str() can be used for conversion.

name = input("Enter your Name : ")
print("Hello" , name)

age = int(input("Enter your age : "))
# The input is converted to an integer using int()
print("Your age will be ", age +1 , "years older next year" ,name)


