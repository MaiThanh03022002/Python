import math
class TD:
    def __init__(self,ma,name,st1,st2):
        self.ma=ma
        self.name=name
        self.st1=st1
        self.st2=st2
    def h(self):
        h1=""
        h2=""
        p1=""
        p2=""
        for i in range(0,2):
            h1+=self.st1[i]
            h2+=self.st2[i]
        for i in range(3,len(self.st1)):
            p1+=self.st1[i]      
            p2+=self.st2[i]      
        h1=int(h1)  
        h2=int(h2)  
        p1=int(p1)  
        p2=int(p2)  
        hy=(h2-h1)*60+(p2-p1)
        hx=int(hy/60)
        px=int(hy%60)
        s=""
        s=str(hx)+" gio "+str(px)+" phut"
        return s
        
t=int(input())
v=[]
for i in range(t):
    a=TD(input(),input(),input(),input())
    v.append(a)
v.sort(key=lambda x: x.h(),reverse=True)
for x in v:
    print(x.ma+" "+x.name+" "+x.h())
