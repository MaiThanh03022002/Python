import datetime
class TP:
    def __init__(self,id,name,sp,bd,kt,dv):
        self.id=id
        self.name=name
        self.sp=sp
        x=datetime.datetime(int(bd[6:]),int(bd[3:5]),int(bd[:2]))
        y=datetime.datetime(int(kt[6:]),int(kt[3:5]),int(kt[:2]))
        time=y-x
        self.day=time.days+1
        if sp[0]=='1':
            self.nop=self.day*25+dv
        elif sp[0]=='2':
            self.nop=self.day*34+dv
        elif sp[0]=='3':
            self.nop=self.day*50+dv
        else:
            self.nop=self.day*80+dv
t=int(input())
a=[]
for i in range(1,t+1):
    if i<10:
        id="KH0"+str(i)
    else:
        id = "KH"+str(i)
    a.append(TP(id,input(),input(),input(),input(),int(input())))
a.sort(key = lambda x: x.nop,reverse=True)
for i in a:
    print(i.id,i.name,i.sp,i.day,i.nop)
   