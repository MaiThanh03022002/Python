n=input()
m=input()
k=int(input())
for i in range(k-1):
    print(n[i],end="")
print(m,end="")
for i in range(k-1,len(n)):
    print(n[i],end="")