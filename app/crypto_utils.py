import base64
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

def generate_private_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)

def private_to_pem(private_key):
    return private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.TraditionalOpenSSL,
        encryption_algorithm=serialization.NoEncryption()
    )

def load_private_key(pem):
    return serialization.load_pem_private_key(pem, password=None)

def base64url(n):
    return base64.urlsafe_b64encode(
        n.to_bytes((n.bit_length()+7)//8, "big")
    ).rstrip(b"=").decode()

def public_to_jwk(public_key, kid):
    numbers = public_key.public_numbers()
    return {
        "kty": "RSA",
        "alg": "RS256",
        "use": "sig",
        "kid": str(kid),
        "n": base64url(numbers.n),
        "e": base64url(numbers.e)
    }
