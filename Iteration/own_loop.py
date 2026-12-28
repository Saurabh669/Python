def own_loop(iterable):
    iterator = iter(iterable)
    while True:
        try :
            print(next(iterator))
        except StopIteration:
            break

a=[1,87,8,0,7,6]
b=range(1,12)
c=(3,5,6,6,3,77,2)
d={0:3,1:7}

own_loop(a)

own_loop(b)
own_loop(c)
own_loop(d)
