#write a program to perform searching activity using linear search and binary search
#lst=[]
#input from user
n=int(input ("Enter the limit: "))
lst=list(map(int,input(f"enter {n} number separated by space ").split()))
print(lst)
"""n=int(input("Enter the number of elements: "))
for i in range(n):
    ele=int(input("Enter the element: "))
    lst.append(ele)
print("The list is: ",lst)"""
#linear search
key=int(input("Enter the element to be searched using linear search: "))
for i in range(n):
    if lst[i]==key:
        print("Element found at position: ",i+1)
        break
else:
    print("Element not found")
#binary search
lst.sort()
print("The sorted list is: ",lst)
key=int(input("Enter the element to be searched using binary search: "))
low=0
high=n-1
while low<=high:
    mid=(low+high)//2
    if lst[mid]==key:
        print("Element found at position: ",mid+1)
        break
    elif lst[mid]<key:
        low=mid+1
    else:
        high=mid-1
else:
    print("Element not found")
