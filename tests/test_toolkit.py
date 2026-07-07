"""Automated tests. Run: pytest -v"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cryptoops import symmetric, hashing, asymmetric, signing, passwords


def test_symmetric_roundtrip():
    key = symmetric.generate_key()
    msg = b"top secret"
    assert symmetric.decrypt_bytes(key, symmetric.encrypt_bytes(key, msg)) == msg


def test_symmetric_wrong_key_fails():
    key, wrong = symmetric.generate_key(), symmetric.generate_key()
    ct = symmetric.encrypt_bytes(key, b"data")
    try:
        symmetric.decrypt_bytes(wrong, ct)
        assert False
    except Exception:
        assert True


def test_hash_is_deterministic():
    assert hashing.hash_bytes(b"abc") == hashing.hash_bytes(b"abc")


def test_hash_changes_on_tamper():
    assert hashing.hash_bytes(b"abc") != hashing.hash_bytes(b"abd")


def test_rsa_roundtrip():
    priv, pub = asymmetric.generate_keypair()
    msg = b"only the private key opens this"
    assert asymmetric.decrypt(priv, asymmetric.encrypt(pub, msg)) == msg


def test_signature_valid_then_tampered():
    priv, pub = asymmetric.generate_keypair()
    sig = signing.sign(priv, b"pay 5000")
    assert signing.verify(pub, b"pay 5000", sig) is True
    assert signing.verify(pub, b"pay 9999", sig) is False


def test_password_salting_and_verify():
    salt_a, hash_a = passwords.hash_password("hunter2")
    salt_b, hash_b = passwords.hash_password("hunter2")
    assert hash_a != hash_b
    assert passwords.verify_password("hunter2", salt_a, hash_a) is True
    assert passwords.verify_password("wrong", salt_a, hash_a) is False