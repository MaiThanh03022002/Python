t=10
b=[]
while t>0:
    t-=1
    a=[int(i) for i in input().split()]
    for i in a:
        k=i%42
        b.append(k)
    if len(b)==10:
        break
c=[]

for i in b:
    if i not in c:
        c.append(i)

print(len(c))