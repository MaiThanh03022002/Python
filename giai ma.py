t=int(input())
while t>0:
    t-=1
    n=input()
    ls=list(n)
    s=''
    for i in range(1,len(n),2):
        for j in range(int(ls[i])):
            s=s+ls[i-1]
    print(s)
