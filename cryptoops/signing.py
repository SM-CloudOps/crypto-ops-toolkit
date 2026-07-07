"""signing.py -- Sign with PRIVATE key, verify with PUBLIC key."""

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.exceptions import InvalidSignature

_PSS = padding.PSS(
    mgf=padding.MGF1(hashes.SHA256()),
    salt_length=padding.PSS.MAX_LENGTH,
)


def sign(private_key, message: bytes) -> bytes:
    """Create a signature using your PRIVATE key."""
    return private_key.sign(message, _PSS, hashes.SHA256())


def verify(public_key, message: bytes, signature: bytes) -> bool:
    """True if the signature is valid for this exact message."""
    try:
        public_key.verify(signature, message, _PSS, hashes.SHA256())
        return True
    except InvalidSignature:
        return False