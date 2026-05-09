import math
class TD:
    def __init__(self,ma,name,st1,st2):
        if(ma<10):
            self.ma="KH0"+str(ma)
        else:
            self.ma="KH"+str(ma)
        self.name=name
        self.sd=st2-st1
    def nop(self):
        if self.sd<=50:
            return self.sd*100+self.sd*100*0.02
        elif self.sd<=100:
            return 50*100+(self.sd-50)*150+(50*100+(self.sd-50)*150)*0.03
        else:
            return 50*100+50*150+(self.sd-100)*200+(50*100+50*150+(self.sd-100)*200)*0.05
        
t=int(input())
v=[]
for i in range(t):
    a=TD(i+1,input(),int(input()),int(input()))
    v.append(a)
v.sort(key=lambda x: x.nop(),reverse=True)
for x in v:
    print(x.ma+" "+x.name+" "+str(round(x.nop())))
