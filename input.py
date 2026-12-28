"""
name = input("Enter Your  name: ")
print("Hello," + name + "!") 


age = input("Enter yourr age: ")
if int(age) < 18:
    print(name + ", you are not eligible to enter this site")
else:
    print (name + ", you are welcome to this site")


a = int(input("Rate your self: "))
b= float (input("Enter your height: "))
print(a,b)
"""

"""
x, y = input("Enter your name and height: ").split()
print(x,y)
"""

"""
import keyword
print(keyword.kwlist)
"""

"""
age = input("Enter your age: ")
if int(age) >= 18: 
    print("You are eligible to vote")
else:
    print("You are not elegible to vote") 
"""

"""
age = int(input("Enter your age: "))
if age <= 12:
    print("you are a child")
elif age <= 18:
    print("you are a teenager")
elif age <= 25:
    print("you are a young adult")
else:
    print("you are a adult")
"""

age = int(input("Enter your age:"))
is_manual = input("Are you a manual worker? (yes/no): ").strip().lower()

if age <=60:
    if is_manual == "yes":
        discount_voucher = int(input("Enter your voucher code: "))
        print("You got 30 percent discount")
        match discount_voucher:
            case 1234:
                print("You got an additional 10 percent discount")
            case 123:
                print("You got an additional 10 percent discount")
            case 12:
                print("You got an additional 10 percent discount")
            case 1:
                print("You got an additional 10 percent discount")
            case _:
                print("Invalid voucher code")    
    else:
        print("You got 20 percent discount")
else:
    print("You are not eligible for discount")
