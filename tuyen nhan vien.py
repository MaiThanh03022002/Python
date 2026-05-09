
class TS:
    def __init__(self,id,name,st2,st3):
        
        self.id="TS0"+str(id)
        if st2>10:st2=st2/10
        if st3>10:st3=st3/10
        self.name=name
        self.st2=st2
        self.st3=st3
        self.tong=(st2+st3)/2
        if(self.tong<5) : self.type="TRUOT"
        elif(self.tong<8): self.type="CAN NHAC"
        elif(self.tong<9.5): self.type="DAT"
        else: self.type="XUAT SAC"
t = int(input())
a = []
i=0
while(t>0):
    t-=1
    a.append(TS(i+1,input(),float(input()) ,float(input()) ))   
    i+=1
a.sort(key = lambda x : x.tong, reverse = True)
for i in a:
    print(i.id,i.name,'{:.2f}'.format(i.tong), i.type)
