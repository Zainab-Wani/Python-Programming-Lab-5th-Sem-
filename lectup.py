"""#30/9/25
Tuple properties:
1) It is a sequence (it allow indexing and slicing)
2) It is an ordered collection
3) It is immutable(operations like insertion,updation and deletion)
4) It may contains duplicate elements
5) It preserve the insertion order
6) It may contains different type of objects
t=tuple(iter)
t=(1,2,3,4)

t=tuple("james")
print(t,type(t))
t=('j','a','m','e','s')
print(t,type(t))
t=10,20,30 #packing
print(t,type(t))
t=[10],[20],[30]
print(t,type(t))
a,b,c=t#unpacking
print(f"a:{a} b:{b} c:{c}")
t=10,20,30,40,50
print(t)
a,*b,c=t #* zero or more parameter accepter
print(a,b,c)

#long approach to swap two numbers
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
print(f"Before swapping: num1={num1} num2={num2}")
temp=num1
num1=num2
num2=temp
print(f"After swapping: num1={num1} num2={num2}")"

num1,num2=int(input("first: ")),int(input("second : "))
print(f"Before swapping: num1= {num1} num2= {num2}")
num1,num2=num2,num1 #swapping using tuple
print(f"After swapping: num1= {num1} num2= {num2}")

#fibonacci series : 0,1,1,2,3,5,8,13,21,34(classic approach)
num1=0
num2=1
print(num1,num2,end=" ")
for i in range(8):
    num3=num1+num2
    print(num3,end=" ")
    num1=num2
    num2=num3

num1,num2=0,1
for i in range(10):
    print(num1,end=" ")
    num1,num2=num2,num1+num2
    
#TUPLE WITH SINGLE ELEMENT
num1=(10,)#10,
print(type(num1))


t=(10,20,30,40,50)
print(t.count(30))
print(t.index(40))
for i in t:
    print(i,end=" ")
print(t[0],t[-1],t[2:-2],)
t[0]=1000 #immutable
print(t)
del(t[-1]) #immutable

t=(12,12.4,12+5j,True,"james",[10,20,30])
t[-1].append(1000)
print(t)"""



