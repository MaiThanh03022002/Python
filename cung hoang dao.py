t=int(input())

while t>0:
    t-=1
    a=[int(i) for i in input().split()]
    if a[0]>=21 and a[1]==3 or a[0]<=19 and a[1]==4:
        print("Bach Duong")
    elif a[0]>=20 and a[1]==4 or a[0]<=20 and a[1]==5:
        print("Kim Nguu")
    elif a[0]>=21 and a[1]==5 or a[0]<=20 and a[1]==6:
        print("Song Tu")
    elif a[0]>=21 and a[1]==6 or a[0]<=22 and a[1]==7:
        print("Cu Giai")
    elif a[0]>=23 and a[1]==7 or a[0]<=22 and a[1]==8:
        print("Su Tu")
    elif a[0]>=23 and a[1]==8 or a[0]<=22 and a[1]==9:
        print("Xu Nu")
    elif a[0]>=23 and a[1]==9 or a[0]<=22 and a[1]==10:
        print("Thien Binh")
    elif a[0]>=23 and a[1]==10 or a[0]<=22 and a[1]==11:
        print("Thien Yet")
    elif a[0]>=23 and a[1]==11 or a[0]<=21 and a[1]==12:
        print("Nhan Ma")
    elif a[0]>=22 and a[1]==12 or a[0]<=19 and a[1]==1:
        print("Ma Ket")
    elif a[0]>=20 and a[1]==1 or a[0]<=18 and a[1]==2:
        print("Bao Binh")
    else:
        print("Song Ngu")
    