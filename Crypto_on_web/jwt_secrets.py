import jwt
import base64
encode_jwt = jwt.encode({'username': 'b00177245', 'admin': True}, "secret", algorithm='HS256')

print("token =", encode_jwt)

# This script generates a JSON Web Token (JWT) with a payload containing a username and admin flag set to True.
# The payload is encoded using the HS256 algorithm and a secret key ("secret").
# Finally, the encoded JWT token is printed for use in authentication or testing scenarios.
