data = [99, 114, 121, 112, 116, 111, 123, 65, 83, 67, 73, 73, 95, 112, 114, 49, 110, 116, 52, 98, 108, 51, 125]

print("FLAG = ", end="")
for number in data:
    print(chr(number), end="")
print()

# This script converts a list of ASCII values into their corresponding characters using the `chr` function.
# It iterates through the list, converts each number to a character, and prints them sequentially to reconstruct the flag.
# The script demonstrates decoding data represented as ASCII values into a readable string.
