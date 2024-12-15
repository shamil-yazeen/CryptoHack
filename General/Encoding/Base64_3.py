import base64

data = "72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf"

data_bytes = bytes.fromhex(data)

data_decode = base64.b64encode(data_bytes)

print("FLAG =", data_decode.decode('utf-8'))

# This script decodes a hexadecimal string into its raw byte representation using `bytes.fromhex`.
# It then encodes the resulting bytes into Base64 format using `base64.b64encode`, converting binary data into a readable string format.
# Finally, it decodes the Base64 bytes into a UTF-8 string and prints the flag, showcasing a common data format transformation.
