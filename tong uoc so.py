import math
t=int(input())
tong=0
while(t>0):
    t-=1
    n=int(input())
    while(n%2==0):
        tong=tong+2
        n=n/2
    while(n%3==0):
        tong=tong+3
        n=n/3
    for k in range(5,int(math.sqrt(n))+1,6):
        while(n%k==0):
            tong=tong+k
            n=n/k
        while(n%(k+2)==0):
            tong=tong+k+2
            n=n/(k+2)
    if(n>1):
        tong=tong+n
print(int(tong))