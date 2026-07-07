"""
MODULE 3 -- Hashing and integrity.

Run me:   python labs/module3_hashing.py

A hash is a one-way fingerprint. Key properties to internalise:
  1. Same input  -> always the same fingerprint.
  2. Tiny change -> completely different fingerprint (the "avalanche effect").
  3. One-way     -> you cannot get the input back from the fingerprint.

Real-world use: when you download software, the vendor publishes the file's
SHA-256. You re-hash your download; if it matches, nobody tampered with it.
This is a core daily task in security operations.
"""

import sys, os
# Make the repo root importable so 'from cryptoops import ...' works
# no matter which directory you run this lab from.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cryptoops import hashing


if __name__ == "__main__":
    a = b"transfer 100 dollars"
    b = b"transfer 900 dollars"  # changed ONE character

    print("input A :", a.decode())
    print("hash  A :", hashing.hash_bytes(a))
    print("input B :", b.decode(), "  (only one digit changed)")
    print("hash  B :", hashing.hash_bytes(b))
    print("\nNotice the two hashes share almost nothing -- one changed digit")
    print("scrambles the entire fingerprint. That is the avalanche effect.")

    print("\n--- Integrity check demo ---")
    with open("_demo.txt", "wb") as fh:
        fh.write(b"important config value = 42")
    good = hashing.hash_file("_demo.txt")
    print("published hash:", good)
    print("verify intact :", hashing.verify_file("_demo.txt", good))

    with open("_demo.txt", "ab") as fh:
        fh.write(b" (secretly altered)")
    print("verify after tampering:", hashing.verify_file("_demo.txt", good),
          "  <- False means we caught the change")

    import os
    os.remove("_demo.txt")
