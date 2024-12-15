#!/usr/bin/env python3

import telnetlib
import json

HOST = "socket.cryptohack.org"
PORT = 11112

tn = telnetlib.Telnet(HOST, PORT)


def readline():
    return tn.read_until(b"\n")

def json_recv():
    line = readline()
    return json.loads(line.decode())

def json_send(hsh):
    request = json.dumps(hsh).encode()
    tn.write(request)


print(readline())
print(readline())
print(readline())
print(readline())


request = {
    "buy": "flag"
}
json_send(request)

response = json_recv()

print("Flag:")
print(response["flag"])

# This script connects to a remote server using Telnet, interacts with it by sending a JSON request to "buy" a flag, and processes the server's response.
# It defines utility functions to read and write JSON messages over the Telnet connection, ensuring structured communication.
# The script retrieves and prints the "flag" from the server's response, demonstrating basic network interaction and data retrieval.
