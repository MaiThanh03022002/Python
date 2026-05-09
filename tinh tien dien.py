def chuanhoa(s):
        s=s+" "
        s=s.title()
        t=[]
        x=""
        for i in s:
            if i==" ":
                if len(x)>0:
                    t.append(x)
                    x=""
            else:
                x=x+i
        k=""
        for i in t:
            k=k+i+" "
        return k
class TD:
    def __init__(self,id,ten,loai,sd,sc):
        if(id<10):
            self.id="KH0"+str(id)
        else:
            self.id="KH"+str(id)
        self.ten=chuanhoa(ten)
        self.loai=loai
        if(self.loai=='A'): self.dm=100
        elif(self.loai=='B'): self.dm=500
        else: self.dm=200
        self.sd=int(sd)
        self.sc=int(sc)
        self.sodien=self.sc-self.sd
        if self.sodien>self.dm:
            self.vuot=self.sodien-self.dm
            self.sodien=self.dm
        else:
            self.vuot=0
    def trongdm(self):
        return self.sodien*450
    def vuotdm(self):
        return self.vuot*1000
    def vat(self):
        return int(self.vuotdm()/20)
    def nop(self):
        return self.trongdm()+self.vuotdm()+self.vat()
t=int(input())
i=0
ls=[]
while(t>0):
    t-=1
    ten=input()
    a=[i for i in input().split()]
    x=TD(i+1,ten,a[0],a[1],a[2])
    ls.append(x)
    i+=1
ls.sort(key=lambda x: x.nop(), reverse=True)
for x in ls:
    print(x.id+" "+x.ten+str(x.trongdm())+" "+str(x.vuotdm())+" "+str(x.vat())+" "+str(x.nop()))
    