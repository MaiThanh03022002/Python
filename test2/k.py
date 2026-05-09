n,m,k =[int (i) for i in input().split()]

a=[[]]
for i in range(n):
    x=[]
    for j in range(m):
        x.append(j+1)
    a.append(x)

print(a)