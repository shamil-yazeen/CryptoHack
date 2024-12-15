# import fastecdsa
# from fastecdsa.point import Point
from Crypto.Util.number import bytes_to_long, long_to_bytes
import telnetlib
import json
import re
from pkcs1 import emsa_pkcs1_v15
from sage.all import *
import fastecdsa
from fastecdsa.point import Point

HOST = "socket.cryptohack.org"
PORT = 13382

def readline():
    return tn.read_until(b"\n")

def json_recv():
    line = readline().decode()
    st = line[line.find('{'):]
    return json.loads(st)

def json_send(hsh):
    request = json.dumps(hsh).encode()
    tn.write(request)

tn = telnetlib.Telnet(HOST, PORT)
print(readline())

G = fastecdsa.curve.P256.G
A = Point(0x3B827FF5E8EA151E6E51F8D0ABF08D90F571914A595891F9998A5BD49DFA3531, 0xAB61705C502CA0F7AA127DEC096B2BBDC9BD3B4281808B3740C320810888592A)
B = int(1//Integers(fastecdsa.curve.P256.q)(3))*A
to_send = json.loads(json.dumps({"private_key": 3, "host": "www.bing.com", "curve": "secp256r1", "generator": [B.x, B.y]}))
json_send(to_send)
print(readline())

# This script uses elliptic curve cryptography (ECC) on the `secp256r1` curve to derive a modified generator point based on the inverse of a private key.
# It connects to a remote service via a telnet session, sends a JSON payload with curve details, and awaits a response.
# The interaction demonstrates ECC manipulations and secure key usage in communication protocols for testing or cryptographic challenges.
