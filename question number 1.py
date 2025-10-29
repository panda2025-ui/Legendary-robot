def celsius_to_fahrenheit(celsius):  #'''define a function'''
    f=(celsius*9/5) + 32 # formula for conversion
    c=(f-32)*5/9
    return f # call back the function
print(celsius_to_fahrenheit(0))

def fahrenheit_to_celsius(fahrenheit):
    c=(fahrenheit-32)*5/9
    f=(c*9/5)+ 32
    return c
print(fahrenheit_to_celsius(98.6))

