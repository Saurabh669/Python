"""
a = (10,20,30,40,50)
b={"Name":"John",}
c="Hello world"
d=[1,2,3,4,5]
e= {1,2,3,4,5}

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
"""


veg = [["banana", "mango", "apple"], ["carrot", "tomato", "potato"], ["onion", "garlic", "ginger"]]

"""
if "banana" in veg:
    print("banana is present in the list")
else :
    print ("banana is not present in the list")
"""
"""
for i in veg:
    if "banana" in i:
        print("banana is present in the list " + str(i)) 
    else :
        print ("banana is not present in the list")
"""




"""
for i in range(1,11):
    print(5 , " * " + str(i) + " = " + str( 5 * i))
  """


a=23454
reverse = 0
sum=0
b = 9
count =0
"""
while a>0:

    digit = a % 10
    reverse = reverse * 10 + digit
    a= a //10 

print("reverse", reverse)
  """
"""
while a>0:
    digit = a % 10
    sum += digit
    a= a//10

print("sum of a" , sum)
  """
"""
for i in range(1,11):
    if i % 2 == 0:
        print (i, "is a even number" )
    else:
        print (i, "is a odd number" ) 
  """
"""
for i in range(1, b+1):
    if b % i == 0:
     count +=1

if count  == 2:
    print(b, "is a prime number")
else:
    print(b, "is not a prime number")

"""
"""
numbers = [10, 45, 20, 80, 30]
max_num=numbers[0]

for num in numbers:
    if num > max_num:
        max_num= num

print(" The maximum number in the numbers is " , max_num)
"""

"""
for i in range (7,0,-1):
    for j in range (1,i+1):
        print(i, end=" ")
    print()
"""


for i in range(1, 6):
    for j in range(5-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*", end="")
print()


