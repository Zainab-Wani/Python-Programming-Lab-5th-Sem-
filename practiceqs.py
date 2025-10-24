#Write a Python function to decode the message. Replace symbols with a single space and 
# reverse each word individually
#Input: "sihT#si@na*egassem"
#Output: "This is an message"
import string
str="sihT#si@na*egassem"
str1=string.ascii_lowercase
str2=str1[::-1]
print(str1,str2,sep="\n")
ttab=str.maketrans(str1,str2)
print(ttab)
res=str.translate(ttab)

print(res)#to get back original string"""
