# 3 * d = 1 [13]
# 3 ** 12 = 1 [13] (Fermat's little theoreme)
# d = 3 ** 11 [13]

element = 3
modulo = 13

print("FLAG =", (3 ** (modulo - 2)) % 13)

# This script calculates the modular multiplicative inverse of `3` modulo `13` using Fermat's Little Theorem, which states `a^(p-1) ≡ 1 (mod p)` for a prime `p`.
# The inverse is computed as `3^(13-2) % 13`, since `3 * d ≡ 1 (mod 13)` implies `d ≡ 3^(13-2) (mod 13)`.
# The calculated inverse is printed as the flag, demonstrating modular arithmetic properties.
