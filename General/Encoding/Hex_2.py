data = "63727970746f7b596f755f77696c6c5f62655f776f726b696e675f776974685f6865785f737472696e67735f615f6c6f747d"

data_bytes = bytes.fromhex(data)

print("FLAG =", data_bytes.decode('utf-8'))

# This script converts a hexadecimal string into its raw byte representation using `bytes.fromhex`.
# It then decodes the resulting bytes into a UTF-8 string, reconstructing the plaintext flag.
# The script demonstrates decoding hex-encoded strings into human-readable text.
