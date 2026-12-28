import sys

# a=5788587667
# b=a
# c=b

# print(id(a))
# print(id(c))
# print(id(b))
# print(sys.getrefcount(a))

#list will have 
g=[1,3,6,7,7]

# 2482969140800
# 2289192233536
print(g.append([2,6]))
print(id(g))
print(sys.getrefcount(g))