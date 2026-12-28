# b=lambda b: "even" if b%2==0 else "odd"  
# print(b(2)) 

# l=[23,54,656,32,22,43,66,75,45,865,42,]

# def return_sum(fun,l):
#     result = 0

#     for i in l:
#         if fun(i):
#             result= result + i
#     return result

# x = lambda x: x%2==0
# y = lambda y: y%2!=0
# z = lambda z: z%3==0

# print(return_sum(x,l))
# print(return_sum(y,l))
# print(return_sum(z,l))


k=[3,5,6,7,9]
print(list(map(lambda x: x*2,k)))

