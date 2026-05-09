
s=input()
demt=0
demh=0
for i in s:
    if i.isupper():
        demh+=1
    if i.islower():
        demt+=1
      
if demh>demt:
    print(s.upper())
else :
    print(s.lower())
