t=int(input())
a=[int(i) for i in input().split()]
sl=10**9
chon=0
for i in a:
    x=i
    tong=0
    for j in a:
        tong+=abs(x-j)
    if tong<sl:
        sl=tong
        chon=x
print(sl,chon)
