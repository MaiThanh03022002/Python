def ok(x,y):
    if len(x)!=len(y):
        return 0
    for i in range(len(x)):
        if x[i]!=y[i]:
            return 0
    return 1
n,m=[int(i) for i in input().split()]
a=[int(i) for i in input().split()]
b=[int(i) for i in input().split()]
A=[]
B=[]
for i in a:
    if i not in A:
        A.append(i)
for i in b:
    if i not in B:
        B.append(i)
A.sort()
B.sort()
if ok(A,B)==1:
    print("YES")
else:
    print("NO")