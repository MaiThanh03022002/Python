t=int(input())
while t>0:
    t-=1
    n=input()
    sum=0
    for i in n:
        sum+=int(i)
    lst=str(sum)
    a=list(lst)
    a.reverse()
    a="".join(a)
    if(int(a)==sum) and len(a)>1:
        print("YES")
    else:
        print("NO")