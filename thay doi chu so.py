def summax(sn,sm,a,b):
    st1=""
    st2=""
    for i in sn:
        if int(i)==a:
            st1+=str(b)
        else:
            st1+=i
    for i in sm:
        if int(i)==a:
            st2+=str(b)
        else:
            st2+=i
    sum=int(st1)+int(st2)
    return sum

def summin(sn,sm,a,b):
    st1=""
    st2=""
    for i in sn:
        if int(i)==b:
            st1+=str(a)
        else:
            st1+=i
    for i in sm:
        if int(i)==b:
            st2+=str(a)
        else:
            st2+=i
    sum=int(st1)+int(st2)
    return sum

def my(a):
    return int(a)
t=int(input())
while t>0:
    t-=1
    a,b=[int(i) for i in input().split()]
    n=input()
    try:
        n=int(n)
        m=int(input())
    except:
        n,m=[int(i) for i in n.split()]
    n=str(n)
    m=str(m)
    sn=list(n)
    sm=list(m)
    if a>b:
        a,b=b,a
    print(summin(sn,sm,a,b),summax(sn,sm,a,b))
