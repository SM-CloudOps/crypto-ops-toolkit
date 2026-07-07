"""
MODULE 4 -- Asymmetric encryption: the public/private key pair.

Run me:   python labs/module4_rsa.py

The big idea that powers the internet:
    - Your PUBLIC key can be shared with the whole world. People use it to
      encrypt messages TO you.
    - Your PRIVATE key stays secret. Only it can decrypt those messages.

This solves symmetric crypto's problem: two strangers can now communicate
securely without ever having met to agree on a shared secret. You publish your
public key; anyone can send you a locked box only you can open.
"""

import sys, os
# Make the repo root importable so 'from cryptoops import ...' works
# no matter which directory you run this lab from.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cryptoops import asymmetric


if __name__ == "__main__":
    private_key, public_key = asymmetric.generate_keypair()
    print("Generated an RSA key pair (2048-bit).")
    print("Think: public key = an open padlock you hand out.")
    print("       private key = the only key that opens those padlocks.\n")

    # Someone else encrypts a message to us using our PUBLIC key.
    secret = b"My private key stays on this machine only."
    locked = asymmetric.encrypt(public_key, secret)
    print("ciphertext (first 48 bytes shown):", locked[:48].hex(), "...")

    # Only WE can unlock it, with our PRIVATE key.
    unlocked = asymmetric.decrypt(private_key, locked)
    print("decrypted with private key:", unlocked.decode())

    print("\n--- Prove the public key CANNOT decrypt ---")
    print("The public key can only lock, never unlock. That asymmetry is the")
    print("whole point -- and it is what Module 5 flips around for signatures.")
