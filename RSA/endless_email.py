from sage.all import *
from Crypto.Util.number import bytes_to_long, long_to_bytes

import gmpy2
from Cryptodome.Util import number
from itertools import combinations


def load_output():
    ret = {'n':[], 'c':[]}
    with open("output.txt", 'rb') as fd:
        while True:
            line = fd.readline()
            if not line: break
            line = line.strip().decode()
            if not line: continue
            
            k, v = line.split('=')
            k = k.strip()
            if k == 'e':
                continue
            ret[k].append(int(v))

    return ret

def decrypt(grps, e):
    for grp in combinations(zip(grps['n'], grps['c']), e):
        N = 1
        for x in grp: N *= x[0]

        M = 0
        for x in grp:
            M += x[1]*number.inverse(N//x[0], x[0])*(N//x[0])
        M %= N
        m, exact = gmpy2.iroot(M, e)
        if exact:
            print(number.long_to_bytes(m))


# Reference
# [Hastad’s Broadcast Attack](https://bitsdeep.com/posts/attacking-rsa-for-fun-and-ctf-points-part-2/)
grps = load_output()
decrypt(grps, 3)

# This script implements Hastad’s Broadcast Attack to exploit a scenario where the same plaintext is RSA-encrypted with the same exponent (`e`) but different moduli (`n`).
# It combines the ciphertexts using the Chinese Remainder Theorem (CRT) to reconstruct the plaintext and uses modular arithmetic to compute the cube root of the result.
# The exact plaintext is printed when the cube root computation is accurate, demonstrating a vulnerability in RSA with insufficient padding and repeated use of `e=3`.
