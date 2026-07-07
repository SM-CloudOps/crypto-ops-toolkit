"""hashing.py -- SHA-256 fingerprints for integrity (one-way, not reversible)."""

import hashlib


def hash_bytes(data: bytes) -> str:
    """Return the SHA-256 fingerprint of some bytes, as a hex string."""
    return hashlib.sha256(data).hexdigest()


def hash_file(path: str) -> str:
    """Return the SHA-256 fingerprint of a file's contents (read in chunks)."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_file(path: str, expected_hash: str) -> bool:
    """True if the file's fingerprint matches the expected value."""
    return hash_file(path).lower() == expected_hash.strip().lower()