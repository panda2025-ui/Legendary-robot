# # # # # # HR = [150,160,110,90,100,120,91,94,96,153,200,270,20,16,112,115,125]


# # # # # # new_born=[]
# # # # # # children=[]
# # # # # # adults=[]
# # # # # outliers=[]
# # # # # for rate in HR:
# # # # #     if 125<=rate<=153:
# # # # #         new_born.append(rate)
# # # # #     elif 110<=rate <= 120:
# # # # #         children.append(rate)
# # # # #     elif 90 <= rate <=100:
# # # # #         adults.append(rate)
# # # # #     else:
# # # # #         outliers.append(rate)
# # # # # print("new newborn heart rate:",new_born)
# # # # # print("children heart rate:",children)
# # # # # # print("outliers heart rate:",outliers)
# # # # # list1=["reading","eating","yes","no"]
# # # # # list2=["bathing","washing""yes","no"]
# # # # # print("what are you doing?")
# # # # # print("reading ")
# # # # # print("are you through ?")
# # # # # print("yes")
# # # # first_name="constance "
# # # # last_name="onyinyechi "
# # # # full_name=first_name + "" + last_name
# # # # print(full_name)
# # # sentence="python is fun"
# # # print("python" in sentence)
# # # print("difficult" in sentence)
# # print("apple"< "banana")
# # # print("Python"< "python")
# # text="   "
# # print("   ".isspace())
# # text="i like java"
# # new_text=text.replace("java","python")
# # print(new_text)
# # text="python is awesome"
# # words=text.split()
# # print(words)
# # name="alice"
# # age=25
# # message="my name is "+ name+ " and i am " +str(age) + " years old"
# # print(message)
# # name="prince"
# # age=20
# # message="my name is {} and i am {} years old".format(name,age)
# # print(message)
# # name="Alex"
# # age=30
# # message="my name is {n} and i am {a} years old".format(n=name,a=age)
# # # print(message)
# # name="hosana"
# # age=24
# # height=5.6
# # message=f" my name is {name} and i am {height} and i am  {age} years old"
# # print(message)
# # price=49.9
# # # print(f"the price is ${price:.2f}")
# password=input(" Enter your password ")
# has_length=len(password) >=8
# has_length=any(char.isdigit()for char in password)
# has_length=any(char.isupper()for char in password)
# has_length=any(char.islower()for char in password)
# if has_length and " has_digit" and "has_upper" and "has_lower":
#     print("print strong password!")
# else:
#     print("weak password.must have 8+ characters with digits.upper and lower case.")
# you can apply loop in turple but not in set and dictionary
# fruits=["apple", "peach", "pear"]
# for fruit in fruits:
#     print(fruit)
#     print(fruit + " pie")
# print(fruits)
            #24/10/2025
# list=[]
# number=[20,9,-13,16,-7,-9,14,23,34,-8-5,30,17]
# for num in number:
#     if num > 0:
#         print(num)
#         continue
#     elif num <0:
#         print("We don jam error!! ")
#         break
        # list.append(num)
#         # print(num)
# list2=[]
# number=[20,9,13,16,-7,-9,14,23,-8,-5,30,17]
# for num in number:
#     if num > 0:
#         list2.append(num)
#     print(num)

# list1=[10,13,25,-5,30,15,0,45]
# list2=[]
# for x in list1:
#     if x >0:
#         list2.append(x)
#     elif x <0:
#         continue
#     else:
#         break
# print(list2)
# def letters(name):
#     return name
# y=letters("oliver")
# print(y)
# def greet():
#     print("hello")
#     print("how do you do ? ")
#     print("aren't you feeling hot")
#     print("enter insde ")
# # greet()
# def my_function():
#     print("how are you")
#     print("what is your name")
#     print("you are beautiful")
# # my_function()
# def greet_with_name(name):
#     print(f"hello {name}")
#     print(f"where are you going to {name }")
#     print(f"you are beautiful {name }")
# greet_with_name("rose")
# length1=20
# width1=10
# length2=15
# width2=25
# length3=50
# width3=2
# def calculate_area(length,width):
#     '''calculate the area and the length of a rectangle'''
#     return length * width
# #  use the functions multiple times
# area1=calculate_area(20,10)
# area2=calculate_area(15,25)
# area3=calculate_area(50,2)
# print(f"area 1:{area1}")
# print(f"area 2:{area2}")
# print(f"area 3:{area3}")
#  clean,maintainable,and re_usable
# length=len
# numbers={1,2,3,4,5}
# print(len(numbers))

# type()=check class of data type
# print(type(10))
# numbers=(1,2,3,4,5)
# print(min(numbers))
# print(max(numbers))
# # sum =calculate the total
# numbers={1,2,3,4,5}
# print(sum(numbers))
# sorted-arrange numbers in an orderly manner
# unsorted={8,5,3,7,6,1,4,2}
# print(sorted(unsorted))
# input=use to get user input
# name=input("Enter your name ") 
# print-is used to display output
# print("hello world")
# def greet(name):
#     print(f"hello {name}")
#     print("nice to meet you")
# greet( "angela") 
for i in range(4):
    for j in range(4):
     print("#",end="")

def greet():
   print(f"hello oliver")
   print(f"welcome to python ")
greet()