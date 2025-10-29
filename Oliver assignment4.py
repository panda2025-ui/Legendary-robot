#  Write a code to do the following: the code takes in two numbers A and B.
# It then subtracts B from A if A is greater than B with the message"A-B='A-B' " 
# where 'A-B' is the difference of A and B. If B is greater than A., 
# it then subtracts A from B and gives the message"B-A='B-A'" where 'B-A'
# the the difference between B and A. When both conditions are  negative,
# the program should give the corresponding message.


# a=int(input("what's A: "))
# b=int(input("what's B: "))
# if a >b:
#     a-b
#     print(f"A-B={a-b}")
# elif b >a:
#     b-a
#     print(f"B-A={b-a}")
# else:
#     print("A and B =are equal")

    # ASSIGNMENT  NO  2

def telling_time(t):
    the_index=0
    for th in t:
        if th.isalpha():
            if time_index % 2==0:
                the_time += th.upper()
            else:
                the_time +=th.lower()
                time_index +=1
                return the_time
            
t=input("what is the time: ")
print(telling_time(t))