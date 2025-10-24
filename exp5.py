#write a program to reverse every kth row in a matrix
lst=[[1,2,3],[4,5,6],[7,8,9]]
print("Original Matrix:",lst)
k=int(input("Enter the value of k: "))
for i in range(len(lst)):
    if (i+1)%k==0:
        lst[i].reverse()
print("Matrix after reversing every kth row: ",lst)



