def gcd(a, b):

    for i in range(min(a, b), 0, -1):
        if a % i == 0 and b % i == 0:
            print("GCD =", i)
            break

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

gcd(num1, num2)