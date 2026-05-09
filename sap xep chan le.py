n=int(input())
a=[]
while(True):
    x=[int(i) for i in input().split()]
    a+=x
    if(len(a)==n):
        break
chan=[]
le=[]
for i in a:
    if i%2==0:
        chan.append(i)
    else:
        le.append(i)
chan.sort()
le.sort()
le.reverse()
k=0
j=0
for i in a:
    if i%2==0:
        print(chan[j],end=" ")
        j+=1
    else:
        print(le[k],end=' ')
        k+=1