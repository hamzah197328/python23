import math
print("Welcome to prime number checker")
print("Lets find special numbers")

def is_prime(n):
    if n < 2:
        return False
    for i in range(2,math.isqrt(n)+1):
        if n % i == 0:
            return False
    return True

def is_palindrome(n):
    return str(n) == str(n)[::-1]

while True:
    num = int(input("enter a number or 0 to exit: ").strip())
    if num == 0:
        print("Exiting...")
        break
    primes = is_prime(num)
    palindrome = is_palindrome(num)
    print("Results:")
    print(f"Prime: {'Yes' if primes else 'No'}")
    print(f"Palindrome: {'Yes' if palindrome else 'No'}")
    print("good bye")
    
    