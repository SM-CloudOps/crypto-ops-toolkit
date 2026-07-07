"""
MODULE 2 -- Symmetric encryption with AES (the real thing).

Run me:   python labs/module2_aes.py

In Module 1 the "key" was a number from 1-25. Here the key is 32 random bytes,
giving more possible keys than there are atoms in the observable universe -- so
brute force is hopeless. That is the leap from a toy cipher to real encryption.

Symmetric = the SAME key encrypts and decrypts. Fast and great for data at rest
(files on your disk). The catch, which Module 4 solves: how do two people who
have never met safely agree on that one shared key?
"""

import sys, os
# Make the repo root importable so 'from cryptoops import ...' works
# no matter which directory you run this lab from.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cryptoops import symmetric


if __name__ == "__main__":
    key = symmetric.generate_key()
    print("generated symmetric key (keep secret):", key.decode())

    message = b"Wire transfer approved: account 001-2345"
    ciphertext = symmetric.encrypt_bytes(key, message)
    recovered = symmetric.decrypt_bytes(key, ciphertext)

    print("\nplaintext :", message.decode())
    print("ciphertext:", ciphertext.decode())
    print("decrypted :", recovered.decode())

    print("\n--- What happens with the WRONG key? ---")
    wrong_key = symmetric.generate_key()
    try:
        symmetric.decrypt_bytes(wrong_key, ciphertext)
    except Exception as e:
        print("decryption with wrong key was REJECTED:", type(e).__name__)
    print("Fernet refuses to return garbage -- it also checks integrity,")
    print("so a wrong key or a tampered ciphertext both fail loudly.")
