def right_triangle(rows):
    for i in range(1,rows + 1):
        for j in range(i):
            print("*", end="")
        print()

def pyramid(rows):
    for i in range(1, rows +1):
        for j in range(rows-i):
            print(" ", end="")
            
        for k in range(2*i-1):
            print("*",end="")
        print()
        

def number_pyramid(rows):
    for i in range(1,rows+1):
        for j in range(rows-i):
            print(" ",end="")
        for k in range(1,i+1):
            print(k,end="")
        print()

right_triangle(4)
print()
pyramid(3)
print()
number_pyramid(3)