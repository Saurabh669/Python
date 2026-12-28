import functools

L=[12,54,565,576,676,3,3543,243,34]

result = functools.reduce(lambda x,y: x if x>y else y,L )
print(result)