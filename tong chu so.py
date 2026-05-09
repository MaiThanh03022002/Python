def bd(a):
    n=0
    for i in s:
        n+=ord(i)-ord('0')
    return str(n)

s= input()
d=0
while(len(s)>1):
    s=bd(s)
    d+=1
print(d)