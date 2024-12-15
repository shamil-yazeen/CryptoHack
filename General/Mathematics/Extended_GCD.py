def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    gcd, u, v = extended_gcd(b, a % b)
    return gcd, v, u - (a // b) * v

p = 26513
q = 32321

print("FLAG =", min(extended_gcd(p, q)))

# This script implements the Extended Euclidean Algorithm to compute the greatest common divisor (GCD) of two numbers `p` and `q`.
# It also calculates integers `u` and `v` such that `p*u + q*v = gcd(p, q)`, enabling modular arithmetic solutions.
# The smallest value among the results is printed as the flag, showcasing number-theoretic computations.
