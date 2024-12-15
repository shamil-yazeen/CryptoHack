given = "label"

print("crypto{", end="")
for x in given:
  print(chr(ord(x)^13), end="")
print("}")

# This script applies an XOR operation with the key `13` to each character of the string "label" to encode or decode it.
# It iterates through the characters, performs `ord(x)^13` to get the transformed ASCII value, and converts it back to a character using `chr`.
# The result is formatted and printed in the "crypto{...}" flag format, showcasing simple XOR-based character transformation.
