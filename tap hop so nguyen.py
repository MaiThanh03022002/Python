m,n=[int(i) for i in input().split()] 
k=[int(i) for i in input().split()]
h=[int(i) for i in input().split()]
k.sort()
h.sort()
x=[]
y=[]
z=[]
a=set(k)
b=set(h)
for i in a:
    if i in b:
        x.append(i)
    else:
        y.append(i)
for i in b:
    if i not in a:
        z.append(i)
x.sort()
y.sort()
z.sort()
for i in x:
    print(i,end=" ")
print()
for i in y:
    print(i,end=" ")
print()
for i in z:
    print(i,end=" ")
print()
