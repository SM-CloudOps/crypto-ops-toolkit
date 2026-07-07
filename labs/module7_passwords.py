"""
MODULE 7 -- Storing passwords correctly (salting and slow hashing).

Run me:   python labs/module7_passwords.py

The #1 breach headline is "company stored passwords in plaintext". The fix:
    - Never store the password itself.
    - Never store a plain fast hash (SHA-256) of it either -- attackers use
      giant precomputed tables ("rainbow tables") to reverse those.
    - DO store a SALTED, SLOW hash. Salt = random per-user bytes so identical
      passwords hash differently. Slow = deliberately expensive so guessing
      billions of passwords becomes impractical.

You never "decrypt" a password. To check a login you re-hash the attempt with
the stored salt and compare. Passwords are verified, never recovered.
"""

import hashlib
import sys, os
# Make the repo root importable so 'from cryptoops import ...' works
# no matter which directory you run this lab from.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cryptoops import passwords


if __name__ == "__main__":
    print("=== The WRONG way: plain SHA-256, no salt ===")
    p1 = hashlib.sha256(b"password123").hexdigest()
    p2 = hashlib.sha256(b"password123").hexdigest()
    print("user A:", p1)
    print("user B:", p2)
    print("Two users with the same password have IDENTICAL hashes -> an")
    print("attacker cracks both at once, and rainbow tables reverse these fast.\n")

    print("=== The RIGHT way: salted, slow Scrypt ===")
    salt_a, hash_a = passwords.hash_password("password123")
    salt_b, hash_b = passwords.hash_password("password123")
    print("user A hash:", hash_a.hex())
    print("user B hash:", hash_b.hex())
    print("Same password, DIFFERENT hashes, thanks to unique random salts.\n")

    print("=== Verifying a login ===")
    print("correct password ->", passwords.verify_password("password123", salt_a, hash_a))
    print("wrong password   ->", passwords.verify_password("letmein", salt_a, hash_a))
