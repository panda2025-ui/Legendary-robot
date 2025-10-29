# original list
numbers=[1,2,3,4,5,6,7,8,9,10]
# filter even numbers
even_numbers=list(filter(lambda x: x % 2 ==0,numbers))
print("evennumbers:",even_numbers)

# sqare all numbers
squared_numbers=list(map(lambda x:x**2,numbers))
print("squared numbers:",squared_numbers)

# filter numbers greater than 50 from squared list
greater_than_50=list(filter(lambda x: x >50,squared_numbers))
print("numbers greater 50:",greater_than_50)