t=int(input())
while t>0:
    t-=1
    n=input()
    l=list(n)
    sum=int(l[0])
    count=True
    for i in range(1,len(l)):
        sum+=int(l[i])
        if abs(int(l[i])-int(l[i-1]))!=2:
            count=False
            break
    if sum%10!=0:
        count=False
    if count:
        print("YES")
    else :
        print("NO")
