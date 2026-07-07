"""asymmetric.py -- RSA: public key locks, private key unlocks."""

from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding


def generate_keypair(key_size: int = 2048):
    """Generate a linked (private_key, public_key) RSA pair."""
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=key_size)
    return private_key, private_key.public_key()


def save_private_key(private_key, path: str) -> None:
    pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    with open(path, "wb") as fh:
        fh.write(pem)


def save_public_key(public_key, path: str) -> None:
    pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    with open(path, "wb") as fh:
        fh.write(pem)


def load_private_key(path: str):
    with open(path, "rb") as fh:
        return serialization.load_pem_private_key(fh.read(), password=None)


def load_public_key(path: str):
    with open(path, "rb") as fh:
        return serialization.load_pem_public_key(fh.read())


_OAEP = padding.OAEP(
    mgf=padding.MGF1(algorithm=hashes.SHA256()),
    algorithm=hashes.SHA256(),
    label=None,
)


def encrypt(public_key, plaintext: bytes) -> bytes:
    """Encrypt with someone's PUBLIC key."""
    return public_key.encrypt(plaintext, _OAEP)


def decrypt(private_key, ciphertext: bytes) -> bytes:
    """Decrypt with YOUR PRIVATE key."""
    return private_key.decrypt(ciphertext, _OAEP)