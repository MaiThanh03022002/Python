n=int(input())
a=[]
for i in range(n):
    x=input()
    a.append(x)
b=[]
for i in range(len(a)):
    if a[i] not in b:
        b.append(a[i])
print(len(b))