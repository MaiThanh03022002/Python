n=int(input())
for i in range(n):
    s=input()
    dem=1
    for i in s:
        if i !='4':
            if i !='7':
                dem=0
    if dem==1:
        print("YES")
    else :
        print("NO")