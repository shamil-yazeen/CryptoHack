def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

a = 66528
b = 52920
print("FLAG =", gcd(a, b))

# This script calculates the greatest common divisor (GCD) of two integers `a` and `b` using the Euclidean algorithm.
# It repeatedly computes the remainder of the division until the remainder becomes zero, at which point the GCD is found.
# The GCD is printed as the flag, showcasing the fundamental concept of division in number theory.
