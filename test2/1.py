import math
n,k=map(int,input().split())
a=int(math.pow(10,k-1))
b= int(math.pow(10,k))
dem=0
for i in range(a,b):
    if dem==10:
        print()
        dem=0
    if math.gcd(n,i)==1:
        print(i,end=" ")
        dem+=1
