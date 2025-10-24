stulist=[]
num=int(input("number of students: "))
for i in range(num):
    d={}
    rno=int(input("enter rollno: "))
    name=input("enter name: ")
    branch=input("enter branch: ")
    email=input("enter email: ")
    d={"rno":rno,"name":name,"branch":branch,"email":email}
    stulist.append(d)
for i in stulist:
    print(i)

#search: 
num=int(input("enter the rollno to search: "))
found=0
for i in stulist:
    if(i["rno"]==num):
        print("found:",i)
        found=1
        break
if(found==0):
    print("not found")