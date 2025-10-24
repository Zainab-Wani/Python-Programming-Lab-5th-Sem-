#Write a program to create a simple calculator using a switch case and function for every operation
"""def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def mod(a,b):
    return a%b
def power(a,b):
    return a**b
print("Select operation:",end=" ")
print("1.Add",end=" ")
print("2.Subtract",end=" ")
print("3.Multiply",end=" ")
print("4.Divide",end=" ")   
print("5.Modulus",end=" ")
print("6.Power")
choice=input("Enter choice(1/2/3/4/5/6): ")
num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))
if choice=='1':
    print(num1,"+",num2,"=",add(num1,num2))
elif choice=='2':
    print(num1,"-",num2,"=",sub(num1,num2))
elif choice=='3':
    print(num1,"*",num2,"=",mul(num1,num2))
elif choice=='4':
    print(num1,"/",num2,"=",div(num1,num2))
elif choice=='5':
    print(num1,"%",num2,"=",mod(num1,num2))
elif choice=='6':
    print(num1,"^",num2,"=",power(num1,num2))
else:
    print("Invalid input")
"""
#Match:switch case
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):

    return a/b
def mod(a,b):
    return a%b
def power(a,b):
    return a**b
print("Select operation:",end=" ")
print("1.Add",end=" ")
print("2.Subtract",end=" ")
print("3.Multiply",end=" ")
print("4.Divide",end=" ")
print("5.Modulus",end=" ")
print("6.Power")
choice=input("Enter choice(1/2/3/4/5/6): ")
num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))
match choice:
    case '1':
        print(num1,"+",num2,"=",add(num1,num2))
    case '2':
        print(num1,"-",num2,"=",sub(num1,num2))
    case '3':
        print(num1,"*",num2,"=",mul(num1,num2))
    case '4':
        print(num1,"/",num2,"=",div(num1,num2))
    case '5':
        print(num1,"%",num2,"=",mod(num1,num2))
    case '6':
        print(num1,"^",num2,"=",power(num1,num2))
    case _:
        print("Invalid input")
#Match:end
