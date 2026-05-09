def bin(n,k):
    x=pow(2,n-1)
    if(k==x): return chr(n+64)
    if(k>x): return bin(n-1,k-x)
    else: return bin(n-1,k)
t=int(input())
while(t>0):
    t-=1;
    n,k=map(int,input().split())
    print(bin(n,k))