#17/09/25
'''welcome=> melcowe
st=input("enetr a string ")
if(len(st)>=4):
  print(st[-2:]+st[2:-2]+st[:2])

st="abracadabra"=>abr$c$d$br$
st=input("enetr a string ")
if(len(st)>=4):
    s=st[0]
    for i in st[1:]:
        if i==st[0]:
            s+='$'
        else:
            s+=i
    print (s)
st=input("enter a string ")
for i in st:
    if i.isupper():
        s+=i.lower()
    else:
        s+=i.upper()
print(s)
'''


