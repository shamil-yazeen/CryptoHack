from Crypto.PublicKey import RSA
from base64 import b64decode ,b16encode
with open('D:/projects/TUD/Secure Communication/cryptohack/clones/cryptohack-solutions-main/General/Dataformats/privacy_enhanced_mail_1f696c053d76a78c2c531bb013a92d4a.pem', "rb" ) as f:
    kobj = RSA.importKey(f.read())
    print(kobj.d)


    # This script reads an RSA private key from a PEM file and parses it using the `Crypto.PublicKey.RSA` module.
# It extracts and prints the private exponent (`d`), which is a critical part of the RSA private key.
# The script demonstrates how to handle RSA key files and access key components for cryptographic operations.
