from Crypto.Util.number import *

integer = 11515195063862318899931685488813747395775516287289682636499965282714637259206269

integer_bytes = long_to_bytes(integer)

print("FLAG =", integer_bytes.decode('utf-8'))

# This script converts a large integer into its corresponding byte representation using `long_to_bytes` from the `Crypto.Util.number` module.
# It then decodes the byte sequence into a UTF-8 string, extracting the plaintext flag from the encoded integer.
# The script demonstrates handling integer-to-text conversions in cryptographic contexts.
