# Multiplication Table Using The For Loop

# x=range(1,13)
# for e in range(1,13):
#     for d in range(1,13):
#         print(e*d,end="\t")
#     print()


      # While Loop,  Code For A Password Checker


password=input("Enter your password")
max_attempts=3
attempts=0
while attempts<max_attempts:
    user_password=input("Enter your password: ")
    if user_password==password:
        print("login successful")
    else:
        attempts+=1
        print(F"incorrect password.you have{max_attempts-attempts}attempts left.")
else:
    print("maximum attempts exceeded.try again later.")