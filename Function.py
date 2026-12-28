# def fun():
#     print("Hello World")
# fun()

# def sum (a,b):
#     sum = a + b
#     print("Sum of a and b is: ", sum)
#     return sum

# sum(5, 10)

# a=30
# b=40
# c=60

# def avg_fun():
#     total = a+b+c
#     avg = total / 3
#     print("Average of " , a, b, c, " is: ", avg)
#     return avg

# avg_fun()


# lst= [2,4,6,78,8,9,9,6,7]
# n=  7

# def fac(list):
#   for i in list:
#     fact = 1
#     fact *= i 
#     print(fact)
  

# fac(fac)


# def lnt_lst(list):
#   for lop in lst:
#     print(lop, end=" ")
# lnt_lst(lst)

# def curr_convert(a):
#     ind = 87
#     usd = a * ind

#     print(a,"USD =",usd,"INR")
#     return usd
# curr_convert(45)

# num= int(input("Enter the number: "))

# def even_odd(num):
#     if num / 2 == 0:
#         print("Odd number")
#     else:
#         print("Even number")
        

# even_odd(num)

# New_Emp = input("Enter the number: ")
# Emp_details = ["Saurabh", 24, "Male", "IT", 10000]
# print(Emp_details)

# def alt_emp(list):
#     return

# f = open("C:\\Users\\8915\\OneDrive\\Desktop\\qunatumintegrator\\i am learnig python.txt", 'r')

# data = f.read(5)

# print(data)
# print(type(data))

# f.close()


# f = open("next.txt",'a+')
# data = f.read()

# f.write("My name is saurabh wakode   3")

# print(data)
# f.close


# with open("next.txt",'w') as f:
#     f.write("My name is Saurabh")

#import os

#os.remove("next.txt")

# with open("practice.txt",'r') as f:
#     data=f.read()

#     new_data = data.replace("java", "python")
#     print(new_data)

# with open("practice.txt",'w') as f:
#     f.write(new_data)


# def check_for_word():
#     word = "learning"
#     with open("practice.txt",'r') as f:
#         data = f.read()
#         if(data.find(word) != -1):
#             print("Found")
#         else:
#             print("Not Found")

# check_for_word()

def Check_by_line():
    word = "learning"
    data = True
    line_no = 1
    with open("practice.txt",'r') as f:
        while data:
            data = f.read()
            if(data in word):
                print(line_no)
                return
                line_no += 1
        return-1

    Check_by_line()