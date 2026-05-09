t=int(input())
while(t>0):
    t-=1
    s=input()
    sum=0
    a=list(s)
    a.sort()
    for i in s:
        if i>='0' and i<='9':
            sum+=int(i)
    x=''
    for i in a:
        if i<'0' or i>'9':
            x+=i
    x=x+str(sum)
    print(x)

