#!/usr/bin/env python3

import sys
# import this

if sys.version_info.major == 2:
    print("You are running Python 2, which is no longer supported. Please update to Python 3.")

ords = [81, 64, 75, 66, 70, 93, 73, 72, 1, 92, 109, 2, 84, 109, 66, 75, 70, 90, 2, 92, 79]

print("FLAG =", "".join(chr(o ^ 0x32) for o in ords))

# This script checks the Python version and warns if the script is being run with Python 2, which is unsupported.
# It deciphers a list of integers (`ords`) by XORing each integer with `0x32` and converting the result to a character using `chr`.
# The decoded characters are joined into a string and printed as the flag in plaintext format.
