import math
import functools
class bangdiem:
    def __init__(self,id, name, t, tv, nn, vl, hh, sh, ls, d, gd, cn):
        self.id=id
        self.name=name
        self.diemtb=(t*2 + tv*2 + nn + vl + hh + sh + ls + d + gd + cn)/12
    def hocluc(self):
        if self.diemtb>=9:
            return "XUAT SAC"
        elif self.diemtb >= 8 :
            return "GIOI"
        elif self.diemtb >= 7 :
            return "KHA"
        elif self.diemtb >= 5 :
            return "TB"
        else:
            return "YEU"
n=int(input())
arr=[]
for i in range(1,n+1):
    if i<10:
        id="HS0"+str(i)
    else:
        id="HS"+str(i)
    s=input()
    a=[float(i) for i in input().split()]
    arr.append(bangdiem(id,s, a[0], a[1], a[2], a[3], a[4], a[5], a[6], a[7], a[8], a[9]))
arr.sort(key= lambda i: i.diemtb,reverse=True)
for i in arr:
    print(i.id,i.name,f"{i.diemtb+0.001:.1f}",i.hocluc())
