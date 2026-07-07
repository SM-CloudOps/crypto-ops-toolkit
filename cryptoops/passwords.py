"""passwords.py -- Store passwords as salted, slow hashes (never plaintext)."""

import os
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


def hash_password(password: str) -> tuple[bytes, bytes]:
    """Return (salt, hash). Store BOTH; the salt is not secret."""
    salt = os.urandom(16)
    kdf = Scrypt(salt=salt, length=32, n=2**14, r=8, p=1)
    derived = kdf.derive(password.encode())
    return salt, derived


def verify_password(password: str, salt: bytes, expected_hash: bytes) -> bool:
    """Check a password attempt against a stored (salt, hash)."""
    kdf = Scrypt(salt=salt, length=32, n=2**14, r=8, p=1)
    try:
        kdf.verify(password.encode(), expected_hash)
        return True
    except Exception:
        return False