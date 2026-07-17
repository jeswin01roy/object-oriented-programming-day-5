# example1
z=lambda x : x**2
a=[1,2,3,4,5,6,7,8,9,10]
result=map(z,a)
print(list(result))


#example2
def toINR(a):
    return a[1] *96.5

products=[
    ("apple watch",1273),
    ("samsung s24 ultra",1480),
    ("hp victus",1146),
    ("nike",122)
]

result= map(toINR,products)
print(list(result))