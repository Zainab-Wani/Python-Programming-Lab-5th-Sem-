#30/09/25
"""Dictionary properties:
1) It is not a sequence(it doesn't allow indexing and slicing)
2) It is an unordered collection(before python 3.7)
3) It is mutable(operations like insertion,updation and deletion)
4) It may contains duplicate values but keys must be unique
5) It doesn't preserve the insertion order
6) It may contains only immutable typ of objects as keys but any type of objects as values

#creating a dictionary:for tight bonding between key and value we use colon(:)
name={"james": 5000,"bond": 5000,"harry":6000,"peter": 3000,"bruce": 20000}
print(name,type(name))

#1)dictionary is not a sequence
#print(name[-1])#error
print(name["james"])#5000

#2dictionary is unordered collection
d1={'r':'red','b':'blue'}
d2={'b':'blue','r':'red'}
print(d1==d2)#True

#3) dictionary is mutable
d=dict()
d={}#empty dictionary
print(d,id(d))
d['r']='red'#insertion
print(d,id(d))
d['b']='blue'
print(d,id(d))

#4) duplicate values for keys are not allowed
d['b']='black'#updation
print(d,id(d))

del d['r'] #deletion
print(d,id(d))
"""
#6) it may contains only immutable type of objects as keys but any type of objects as values
d={"int":10,"str":"james","list":[10,20,30],"tuple":(10,20,30)}
print(d)


