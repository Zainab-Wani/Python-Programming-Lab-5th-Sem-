""" 24/06/2025
->List Properties:
1)It is sequence (it allow indexing and slicing).
2)It is an ordered collection.
3)It is mutable (operations like insertion updation and deletion are allowed).
4)It may contain duplicate values.
5)It preserves the order of insertion.
6)It may contains different types of obejects.(It is heterogeneous (it can contain different types of objects))
7)It is dynamic (it can grow and shrink at runtime).
8)It is heterogeneous (it can contain different types of objects).
e.g:
'james' "james" =>string
[12,12,13,23] =>list
[12 23 34 45 57] =>ndarray
(12,23,34,446) =>tuple
{12,23,34,45} =>set
{1:12,2:45} =>dict

Methods to represnt list:
1)list() ->when we want to convert existing obj to list
2)[] ->when we create a new list
"""

"""lst=list()#new list
lst=[]
#print(lst,type(lst)) 
st="hello"#string to list
lst=list(st)
#print(lst,type(lst))
lst=['h', 'e', 'l', 'l', 'o'] #list 
#print(lst,type(lst))
#lst=list(12345)
#print(lst,type(lst))#TypeError: 'int' object is not iterable"""
"""
    # 1  2  3  4  5
lst=[10,20,30,40,50]#list of integers
    # -5 -4 -3 -2 -1
for i in lst:
    print(i,end=" ")
#first element
print("\nFirst element:",lst[0])
#last element
print("Last element:",lst[-1])
#slicing
print("Slicing:",lst[1:4])#from 1 to 
#reversing
#order is dependent
lst1=[10,20]
lst2=[20,10]
print(lst1==lst2)"""

"""#26-06-2025 different types of objects in list
lst=[12,12.5,12+5j,"james",True,[10,20,30],sum,len]
for i in lst:
    print(i,type(i))

print(lst[-1]("james"))
print(lst[-2](1,2,3,4,5,6))"""

"""#list is mutable
lst=[]
print(lst,id(lst))
lst.append(10)
print(lst,id(lst))
lst.append(20)
print(lst,id(lst))
lst.append(30)
print(lst,id(lst))
del lst[-1]
print(lst,id(lst))
del lst[-1]
print(lst,id(lst))
"""

"""lst=[[1,2,3],[4,5,6],[7,8,9]]
print(lst)
#print even * odd space
for cl in lst:
    for i in cl:
        if i%2==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

#print square of each element
for cl in lst:
    for el in cl:
        print(el**2,end=" ")
    print()
#index
for i in range(len(lst)):
    for j in range(len(lst[i])):
        print((i,j),end=" ")
    print()

#update each element to its square
for i in range(len(lst)):
    for j in range(len(lst[i])):
        lst[i][j]=lst[i][j]**2
    
print(lst)

#print square of each element:
lst=[[1,2,3],4,5,6,[7,8,9]]
for i in lst:
    if type(i) == list:
        for j in i:
            print(j**2,end=" ")
    else:
        print(i**2,end=" ")

#print run time inputs to list
lst=[]
n=int(input("no of inputs:"))
for i in range(n):
    #num=int(input("enter the num:"))
    #lst.append(int(input("enter the num:")))
    lst.append(eval(input("enter the obj:")))
print(lst)


#functions of list 
#append adds element at the end of the list
lst=list()
lst.append("james")
lst.append("King")
lst.append("neena")
print(lst)
#insert adds element at specified index
lst.insert(1,"paul")
print(lst)
lst.insert(1,"paul")
print(lst)
#count counts the no of occurrences of specified element
print(lst.count("paul"))
#index returns the index of first occurrence of specified element
print(lst.index("paul"))"""

"""#extend adds elements of another list to the existing list
lst1=["red","green","blue"]
lst2=["voilet","cylan"]
#lst1=lst1+lst2,
# this will make the new lst in the memory without changing the original lst1
#for i in lst2:
#   lst1.append(i)
lst1.extend(lst2)
print(lst1)

#range function to create list
lst=list(range(2,11,2))
print(lst)
#pop removes and returns the last element of the list
#lst.pop()
#print(lst)
#store the removed element
res=lst.pop()
print(f"popped element is {res}")
print(lst)
# pop the specified element from the list
lst.pop(1)
print(lst)

#remove removes the specified index element from the list
lst=["james","king","neena","blake","neena","anna"]
lst.remove("neena")
print(lst)
del(lst[0])
print(lst)
lst.clear()
print(lst)

#sorting a list:modifies the original list
lst=["james","king","neena","blake","neena","anna"]
print(f"before sort {lst}")
lst.sort()#ascending order
print(f"after sort {lst}")
lst.sort(reverse=True)#descending order
print(f"after sort {lst}")
#sorted():returns a new sorted list without modifying the original list
lst=["james","king","neena","blake","neena","anna"]
print(f"before sort {lst}")
res=sorted(lst)
print(f"after sort {lst}")
print(f"new sorted list {res}")
#reversed():returns a new reversed list without modifying the original list
res=reversed(lst)
print(f"original list {lst}")
print(f"new reversed list {list(res)}")

#26/06/2025
lst=["james","king","neena","blake","neena","anna"]
print(f"before reverse:{lst}")
#lst.reverse()#modifies the original list
result=list(reversed(lst))#returns a new reversed list without modifying the original list
print(f"after reverse:{lst}")
print(f"new reversed list:{result}")

#internning of list
#lst1 and lst2 are pointing to the same object in the memory
lst1=[1,[100]]
lst2=lst1
print(lst1,lst2)
print(id(lst1),id(lst2))

#copy():creates a shallow copy of the list
lst1=[1,[100]]
lst2=lst1.copy()
print(lst1,lst2)
print(id(lst1),id(lst2))
lst2[0]=20
lst2[1].append(200)
print(lst1,lst2)
#deepcopy():creates a deep copy of the list & func of copy module
import copy
lst1=[1,[100]]
lst2=copy.deepcopy(lst1)"""