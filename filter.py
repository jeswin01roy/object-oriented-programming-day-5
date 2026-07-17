def iseven(a):
    if(a%2==0):
        return a
    
def isprime(a):
    flag=0
    for i in range(2,a):
        if(a%i==0):
            flag=flag+1
    if(flag==0):
        return a
numbers=[21,2,3,4,5,6,7,8,9,10,11,12,13,90,91,35,44]

result= filter(isprime,numbers)
print(list(result))

res= filter(iseven,numbers)
print(list(res))