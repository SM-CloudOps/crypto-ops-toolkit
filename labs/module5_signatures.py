"""
MODULE 5 -- Digital signatures.

Run me:   python labs/module5_signatures.py

Signatures use the key pair in the OPPOSITE direction from encryption:
    - You SIGN with your PRIVATE key.
    - Anyone VERIFIES with your PUBLIC key.

A valid signature proves BOTH:
    - Authenticity: it really came from you (only your private key could sign).
    - Integrity: the message was not changed since you signed it.

This is how a bank knows a payment instruction is genuine, and how your browser
knows a website's certificate is legitimate.
"""

import sys, os
# Make the repo root importable so 'from cryptoops import ...' works
# no matter which directory you run this lab from.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cryptoops import asymmetric, signing


if __name__ == "__main__":
    private_key, public_key = asymmetric.generate_keypair()

    message = b"Pay vendor invoice #4471: amount 5000.00"
    signature = signing.sign(private_key, message)
    print("message  :", message.decode())
    print("signed with the PRIVATE key.")
    print("verify with PUBLIC key ->", signing.verify(public_key, message, signature))

    print("\n--- Attacker tampers with the amount ---")
    forged = b"Pay vendor invoice #4471: amount 9999.00"
    print("forged   :", forged.decode())
    print("verify forged message ->", signing.verify(public_key, forged, signature))
    print("False -> the signature no longer matches the (changed) message.")
    print("The attacker cannot produce a new valid signature without the")
    print("private key, which they do not have. That is non-repudiation.")
