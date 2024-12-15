from sage.all import *

P = 2
N = 50
E = 31337

FLAG = b'crypto{??????????????????????????}'

def recover_plaintext(mat):
    temp = ""
    for i in range(N):
        for j in range(N):
            temp = temp + str(mat[j][i])

    temp = temp[:len(FLAG) * 8]
    return int(temp, 2).to_bytes((len(temp) + 7) // 8, 'big')

def load_matrix(fname):
    data = open(fname, 'r').read().strip()
    rows = [list(map(int, row)) for row in data.splitlines()]
    return Matrix(GF(P), rows)

ciphertext = load_matrix("flag.enc")
d = pow(E, -1, ciphertext.multiplicative_order())
mat = ciphertext ** d
print(recover_plaintext(mat))

# This script decrypts an encrypted binary matrix by calculating the modular inverse of an exponent and applying matrix exponentiation.
# It reconstructs the plaintext by extracting the binary representation of the decrypted matrix and converting it back into bytes.
# This approach demonstrates using algebraic structures and modular arithmetic to recover the original flag from the ciphertext.
