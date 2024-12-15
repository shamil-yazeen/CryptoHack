import jwt
encoded_jwt = b"eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJmbGFnIjoiY3J5cHRve2p3dF9jb250ZW50c19jYW5fYmVfZWFzaWx5X3ZpZXdlZH0iLCJ1c2VyIjoiQ3J5cHRvIE1jSGFjayIsImV4cCI6MjAwNTAzMzQ5M30.shKSmZfgGVvd2OSB2CGezzJ3N6WAULo3w9zCl_T47KQ"
jwt.decode(encoded_jwt, algorithms=["HS256"], options={"verify_signature": False})

# This script decodes a predefined JWT token without verifying the signature by disabling signature verification.
# It uses the HS256 algorithm to interpret the payload, which contains specific data like user and flag information.
# This approach is commonly used to analyze or debug JWT payloads without needing the secret key.
