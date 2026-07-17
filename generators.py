def mydata():
    yield "one"
    yield "two"
    yield "three"
    yield "four"
    yield "five"
    

a=mydata()
print(next(a))
print(next(a))

      #or
def inifinz():
    i=1
    while(True):
        yield i            # canstore infinit numbers or process  inifine_numbers
        i = i + 1

inifine_numbers=inifinz()
print(inifine_numbers)
for i in inifine_numbers:
    print(i)


     #or
import sys
a=[]
for i in range(1,10000000):
    a.append(i)

def crore():                                    #can store data in less space or memory
    for i in range(1,10000000):
        yield i

b=crore()
print(sys.getsizeof(a))
print(sys.getsizeof(b))