from cryptography.fernet import Fernet

def generate_key() -> bytes:
    """ Create a brand-new random symmetric key. Keep this Secret. """
    return Fernet.generate_key()

def encrypt_bytes(key: bytes, plaintext: bytes) -> bytes:
    """Turn readable plaintext into scrambled ciphertext using the key."""
    f = Fernet(key)
    return f.encrypt(plaintext)


def decrypt_bytes(key: bytes, ciphertext: bytes) -> bytes:
    """Turn ciphertext back into plaintext using the SAME key."""
    f = Fernet(key)
    return f.decrypt(ciphertext)

def encrypt_file(key: bytes, in_path: str, out_path: str) -> None:
    with open(in_path, "rb") as fh:
        data = fh.read()
    with open(out_path, "wb") as fh:
        fh.write(encrypt_bytes(key, data))


def decrypt_file(key: bytes, in_path: str, out_path: str) -> None:
    with open(in_path, "rb") as fh:
        data = fh.read()
    with open(out_path, "wb") as fh:
        fh.write(decrypt_bytes(key, data))
