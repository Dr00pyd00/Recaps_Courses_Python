
def my_gen(n):
    x = 0
    while x <= n:
        yield x 
        x+=1


gen = my_gen(15)


for i in gen:
    print(i)
