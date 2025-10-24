"""write a python program taht accepts the length of three sides of a triangle as 
inputs. The program should check whether the triangle is a right angled triangle or not
(using Pythagoras theorem).Also find out its area using heron's formula"""
import math
a=float(input("Enter length of first side: "))
b=float(input("Enter length of second side: "))
c=float(input("Enter length of third side: "))
#check for right angled triangle
if a**2+b**2==c**2 or b**2+c**2==a**2 or c**2+a**2==b**2:
    print("The triangle is a right angled triangle")
    #find area using heron's formula
    s=(a+b+c)/2
    area=math.sqrt(s*(s-a)*(s-b)*(s-c))
    print("The area of the triangle is: ",area)
else:
    print("The triangle is not a right angled triangle")
