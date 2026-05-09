import itertools


n=[int(i) for i in input().split()]
lst= [ int(i) for i in input().split()]
a=[]
for i in lst:
    if i not in a:
        a.append(i)
a.sort()
com=itertools.combinations(a,n[1])
for i in com:
    for j in i:
        print(j,end=" ")
    print()




