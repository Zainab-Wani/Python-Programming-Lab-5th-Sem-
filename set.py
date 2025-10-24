#Set Properties:
"""1) It is not a sequence (indexing and slicing are not allowed).
2) It is an unordered collection.
3) It is mutable (we can add or remove elements).
4) It does not allow duplicate elements.
5) It cant preserve the insertion order.
6) It can contain only mutable types of objects.
"""

"""st = set("MISSISSIPPI")
print(st)"""

"""st = set(['M','I'])
print(st)"""

"""st = {"james","james","king","blake","king"}
print(st)
"""

"""st1 = {"red","blue"}
st2 = {"blue","red"}
print(st1==st2)"""

"""st = set()
st.add(10)
print(st,id(st))
st.add(20)
print(st,id(st))
st.add(30)
print(st,id(st))
st.remove(20)
print(st)
st.remove(10)
print(st)
st.remove(30)
print(st)

st = {12, 13.3, 12+5j, True, (12), "James"}
print(st)

fac = {"c","cpp","java","php"}
stu = {"js","python","c","cpp"}
#newset = fac.union(stu)
#print("union",newset)

print("Fac:",fac)
print("Stu:",stu)
newset = fac.intersection(stu)
print("intersection",newset)

newset = fac.difference(stu)
print("Difference",newset)

st1={"red","green","blue"}
st2={"green"}
print(st2.issubset(st1))"

fac={"c","cpp","java","php"}
stu = {"js","python","c","cpp"}

print(fac|stu)
print(fac&stu)
print(fac-stu)
print(stu-fac)
print(stu^fac)

lst=frozenset(["james","neen","neena","blake","james"])
print(lst)"""

a=["james","neen","neena","blake","james"]
for i,j in enumerate(a):
    print(i,j)
