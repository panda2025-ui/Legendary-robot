# workers_age=(input("Enter workers_age?")).strip()
# if workers_age.isdigit():
#     age=int(workers_age)
#     retirement_age=age + 35
#     print(retirement_age)
# else:
#     print("you de mad!! Enter your age in figure")
# try:
#     value=int(input("Enter a number: "))
#     result=100/value
#     print(result)
# except ZeroDivisionError:
#     print("You cannot divide by zero")
# except ValueError:
#     print("put a valid number")
# finally:
#     print("🪣")
# value=int(input("Enter a nmber " ))
# result=100/value
# print(result)
# retirement_age calculator
# try:
#     worker_age=input("Enter workers age: ").strip()
#     if not worker_age.isdigit():
#      raise ValueError("Enter age in figure")
#     age=int(worker_age)
#     if not 18 <= age <= 25:
#      raise ValueError('worker\'s age must be between 18 and 25')
# except ValueError as e:
#    print(f"Enter correct informaation:{e}")
# else:
#    retirement_age=age + 25
#    print(f"you will retire at age {retirement_age} years old.")
#  using finally block
''' EVEN_NUMBERS COLLECT'''




class ZeroError(Exception):
    ''''This is the error raised if the number is zero'''
even_numbers=[]
while True:
    try:
        number=input("Enter numbers: ")
        if not number.isdigit():
            raise ValueError("Enter number in figure")
        numbers=int(number)
        if number == 0: 
            raise ZeroError("Enter a number greater than 2")
        if numbers < 2:
            raise ValueError("Enter numbers greater than 2")
    except ValueError as v:
        print(f'Invalid input {v}')
    else:
        if numbers % 2==0:
            even_numbers.append(numbers)
            print("this number is even number")
            print(f'Even numbers collected are:{even_numbers}')
        else:
            print('the number is odd')
    finally:
            print('thank you for trying')

      








        





   


   
    



# try:
#     f=open("data.txt", "r")
#     content=f.read()
# except FileNotFoundError:
#     print("file not found.")
# finally:
#     print("clossing file....")