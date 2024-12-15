import os
from PIL import Image, ImageChops

# Define file paths
path1 = r"D:\projects\TUD\Secure Communication\cryptohack\clones\cryptohack-solutions-main\General\XOR\lemur.png"
path2 = r"D:\projects\TUD\Secure Communication\cryptohack\clones\cryptohack-solutions-main\General\XOR\flag.png"

# Check if files exist
if not os.path.exists(path1):
    print(f"Error: File not found - {path1}")
    exit()

if not os.path.exists(path2):
    print(f"Error: File not found - {path2}")
    exit()

# Load images
im1 = Image.open(path1)
im2 = Image.open(path2)

# Compute the difference
im3 = ImageChops.difference(im1, im2)

# Display and save the result
im3.show()
output_path = r"D:\projects\TUD\Secure Communication\cryptohack\clones\cryptohack-solutions-main\General\XOR\final.png"
im3.save(output_path)
print(f"Result saved at: {output_path}")
