# """10/10/25
# Function Demo
# Dev by KSG (doc string or module purpose )"""
# def add(num1:int,num2:int)->int:
#     """add 2 numbers and 
#     return an integer""" #block level comment 
#     return num1+num2 #return sum to its call env (inline comment)
# print(help(add))# help in this is referred by docuemntation in this case

#    4) * vararg : variable argument
#   5) ** keyvararg: keyword variable argument

# def add(*vararg):#*positional argument is for extra parameter intake n number
#     #var arg demo
#     print(vararg)
# add()
# add(1)
# add(1,2)
# add(1,2,3)
# add(1,2,3,4)
# add(1,2,3,4,5,6)

# def add(*vararg):#*positional argument is for extra parameter intake n number and sum n number
    # var arg demo
    # sum=0
    # for i in vararg:
    #     sum+=i
    # print(f"sum of num={sum}")
#      print(f"sum of num={sum(vararg)}")
   
# add()
# add(1)
# add(1,2)
# add(1,2,3)
# add(1,2,3,4)
# add(1,2,3,4,5,6)

# def add(**keyvararg):# variable keyword argument 
#     #var arg demo
#     print(keyvararg)
#     print("sum of elements=",sum(keyvararg.values()))
# add(a=10,b=20,c=30,d=40)

#order of arguments:
# def testpara(a,b,*c,d=10,e=20,**f):
#     print(f"""
#         a={a}  
#         b={b}  
#         c={c}  
#         d={d}  
#         e={e}  
#         f={f}  
#         """)
#             #10 
#             #20
#             #(30,40,50)
#             #10
#             #20
#             # f={x:100,y:200,z=300}
# testpara(10,20,30,40,50,x=100,y=200,z=300)
# testpara(10,20,30,40,50,x=100,y=200,z=300,d=1000,e=2000)

# def greet():
#     return("Hello world")
# res=greet #if we dont add parentheisis then we need the address of the identifiers other normal calling happens
# #res=greet()
# #print(res)
# print(res())  #this also gives the calling of function 

def outer():
    print("hello from outer function")
    def inner():
        print("hello from inner funtioon")
    return inner
   # inner()
i=outer()
i()