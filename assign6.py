"""Forest Species Tracker
Background:
You're a data analyst for the Wildlife Conservation Authority of India. You’ve been assigned the task of managing and analyzing species data from two major forest reserves: Forest A and Forest B.
Your job is to use Python sets to track changes in species, analyze biodiversity, and maintain accurate records.
forest_A = {'Tiger', 'Elephant', 'Deer', 'Monkey', 'Peacock'}
forest_B = {'Deer', 'Monkey', 'Bear', 'Leopard', 'Fox'}

Tasks
Basic Operations
1.	Add 'Wolf' to Forest A.
2.	Add 'Wolf' to Forest B.
3.	Remove 'Elephant' from Forest A using remove().
4.	Discard 'Tiger' from Forest B using discard() (it’s not present, should not raise error).
5.	Try to remove 'Panda' from Forest A using discard() and explain what happens.
6.	Try to remove 'Panda' from Forest A using remove() and observe the difference
"""
forest_A = {'Tiger', 'Elephant', 'Deer', 'Monkey', 'Peacock'}
forest_B = {'Deer', 'Monkey', 'Bear', 'Leopard', 'Fox'}

"""forest_A.add("wolf")
print(forest_A)
forest_A.add("wolf")
print(forest_A)
forest_A.remove("Elephant")
print(forest_A)
forest_A.remove("Tiger")
print(forest_A)
forest_A.discard("Tiger")
print(forest_A)


Set Arithmetic & Comparison
7.	Find and display the species common to both forests.
8.	Find species only in Forest A, not in Forest B.
9.	Find species only in Forest B, not in Forest A.
10.	Get species found in either Forest A or B (but not both).
11.	Create a set of all unique species from both forests.
12.	Find how many total unique species exist between both forests.

print(forest_A & forest_B)
print(forest_A - forest_B)
print(forest_B - forest_A)
print(forest_A ^ forest_B)
print(forest_A | forest_B)
print(len(forest_A | forest_B))
"""

"""Advanced Set Analysis
13.	Create a new set protected = {'Tiger', 'Elephant', 'Deer'}. Check if protected is a subset of Forest A.
14.	Check if Forest A is a superset of protected.
15.	Check if Forest B is disjoint from {'Zebra', 'Giraffe'}.
16.	Check if Forest A and Forest B are disjoint.
17.	Find if 'Peacock' is present in Forest B.
18.	Find if 'Bear' is present in Forest A.
 
new_set= {'Tiger', 'Elephant', 'Deer'}
print(new_set.issubset(forest_A))
print(forest_A.issuperset(new_set))
new={'Zebra', 'Giraffe'}
print(new.isdisjoint(forest_B))
print(forest_A.isdisjoint(forest_B))
print(" Peacock" in (forest_B))
print(" Bear" in (forest_A))"""


"""Copy and Backup
19.	Create a copy of Forest A as forest_A_backup.
20.	Clear the contents of forest_A_backup and show that original Forest A remains unaffected.

forest_A_backup=forest_A.copy()
print(forest_A_backup)
forest_A_backup.clear()"""

"""
Using Loops and Membership
21.	Print each species in Forest A one by one.
22.	Count how many species in Forest A contain the letter 'e'.
23.	Create a list of species from Forest A that have more than 5 letters.
________________________________________
Dynamic Updates
24.	Add multiple new species ('Panda', 'Cheetah', 'Crocodile') to Forest A using update() method.
25.	Remove species from Forest A that are not endangered, 
"""

