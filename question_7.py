def is_prime(number): # define the function 
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True

def find_primes(start, end):
    primes = []
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)
    return primes

print(find_primes(1, 20))  # Output: [2, 3, 5, 7, 11, 13, 17, 19]