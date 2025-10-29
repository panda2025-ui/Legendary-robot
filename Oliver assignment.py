list1=[]
list2=[]
# inputs for list1
while True:
    item=input("enter item for list1: ")
    list1.append(item)
    if input("Are you through with list1? (yes/no)").lower()=='yes':
        break
#inputs for list2
while True:
    item=input("Enter item for list2: ")
    list2.append(item)
    if input("Are you through with list2? (yes/no): ").lower()=='yes':
        break
# check if length match
if len(list1) !=len(list2):
    print("length of lists don't match")
else:
    print("lengths match. proceeding")
    print('.')
    import time
    time.sleep(1)
    print('.')
    time.sleep(1)
    print('.')
    time.sleep(1)
# create a dictionary from list1 and list2
my_dict={}
for i in range(len(list1)):
        my_dict[list1[i]]=list2[i]
print("created dictinary:", my_dict)