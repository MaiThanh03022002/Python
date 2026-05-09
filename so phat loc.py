t=int(input())
while t>0:
    t-=1
    n=input()
    dem=False
    if n[len(n)-1]=="6" and n[len(n)-2]=="8":
        dem=True
    if dem:
        print("YES")
    else :
        print("NO")