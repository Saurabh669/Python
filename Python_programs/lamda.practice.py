

# l=[5]

# x = int(input("guess the number  from 1 to 10:"))


# result = lambda x: x==l[0]

# print(result(x))





l=12345

try:
    x = int(input("Enter the pin :"))
    result = lambda x:("welcome") if x==l else ("Get out!")
    print(result(x))
except ValueError:
    print("Enter the numerical value")
except Exception:
    print("Enter the numerical value")





