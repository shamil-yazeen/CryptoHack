import pwn
import re

data = bytes.fromhex("73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d")

for i in range(2 ** 8):
    flag = pwn.xor(data, i)
    if re.search("crypto", str(flag)):
        print("FLAG =", flag.decode('utf-8'))# This script attempts to XOR-decrypt a given hex-encoded ciphertext by brute-forcing all possible 8-bit keys (0-255).
# For each key, the script applies the XOR operation to the ciphertext and checks if the resulting plaintext contains the word "crypto" using regex.
# When a valid plaintext is found, it prints the decrypted flag, showcasing a brute-force approach to solving XOR encryption.
