# # types of function
# # built in function e.g print function
# # def is used to define a function.it filters positive numbers(input list):
# # e.g def greet.every function must have a parenthesis open and close().every time we want to use a def fuction we have to add a colon it signify that a command to be executed is coming next
# #example greet() print ('hello') any first intruction or command that comes after defining a function is called the body of the of the function.
# def greet():
#     return
# greet() #to use a function after defining it you need to call it outside the identation not inside.
# when defining a function it is called a parammeters before it can be called a variable.
# a=6
# b=5
# def multi(n,m): # takes two numbers n and m
#     ''' this is for multiplication'''
#     print(n*m)
# multi(a,b)
# multi(a,b)# the number of arguments must be equal to parameters the place holder in a parenthesis when defining a function is called a parameter
# and the values inside the parenthesis when we call the fuction is called an argument.

# def fruits(fruit1,fruit2):
#     return fruit1,fruit2
# y=fruits("apple","orange")
# print(f"i love {y}")

# def add (n,m):
#     return(n+m)
# y=add(6,2)
# # print(y)
#t is not part of the code it is just an illustration
# def discount(price,percentage):
#     d= price *(percentage/100)
#     selling_price=d
#     return selling_price
# y=discount(1500,20)
# print(f"discounted price is {y}")
# print(price)
# def scores(*args): # python is informed that the number of argument is unknown
#     total=sum *args
# def add (*numbers):
#     total =sum(numbers)
#     return total
# y=add(10,20,30)
# print(y)
# def user_profile(**details):
#     profile={}
#     for key,value in details.items():
#         profile[key]=value
#     return profile
# user=user_profile(name="oliver",age=20,sex="male",tribe="igbo")
# print(user)
# there are two ways of defining a variable.they are global variable and local variable
# local variable are the ones we declare  within the function
# global variale is the one we declare outside te function they can be use outside the function

def get_age(Name):
    '''this function gets your age'''
    user_age=input("how old are you ?") # gets user age
    return f'{Name},you are {user_age} old.'
print(get_age("chima"))
