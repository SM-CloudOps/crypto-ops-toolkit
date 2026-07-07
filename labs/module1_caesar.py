"""
MODULE 1 -- Foundations: what "encryption", "key", and "algorithm" really mean.

Run me:   python labs/module1_caesar.py

The Caesar cipher is the oldest trick in the book: shift every letter forward
by a fixed number of positions. With a shift of 3, A->D, B->E, C->F ...

Map this onto the vocabulary you will use for the rest of your career:
    - PLAINTEXT  : the original readable message
    - ALGORITHM  : the METHOD ("shift each letter")           <- public, everyone knows it
    - KEY        : the SECRET setting ("shift by 3")          <- secret, this is what protects you
    - CIPHERTEXT : the scrambled result

A huge lesson hides here (Kerckhoffs's principle): security should come from
keeping the KEY secret, NOT from keeping the ALGORITHM secret. Real algorithms
like AES are fully public and still secure, because the key is what matters.
The Caesar cipher is INSECURE (only 25 possible keys -- trivial to guess), which
is exactly why we move on to AES in Module 2.
"""


def caesar(text: str, shift: int) -> str:
    result = []
    for ch in text:
        if ch.isupper():
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        elif ch.islower():
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        else:
            result.append(ch)  # leave spaces, punctuation, digits untouched
    return "".join(result)


def encrypt(plaintext: str, key: int) -> str:
    return caesar(plaintext, key)


def decrypt(ciphertext: str, key: int) -> str:
    return caesar(ciphertext, -key)  # decrypting is just shifting the other way


if __name__ == "__main__":
    plaintext = "Meet me at the bank at noon"
    key = 3

    ciphertext = encrypt(plaintext, key)
    recovered = decrypt(ciphertext, key)

    print("plaintext :", plaintext)
    print("key (shift):", key)
    print("ciphertext :", ciphertext)
    print("decrypted  :", recovered)

    print("\n--- Why this is INSECURE: brute-forcing all 25 keys ---")
    for guess in range(1, 26):
        print(f"  key={guess:2d} -> {decrypt(ciphertext, guess)}")
    print("\nAn attacker just reads the one that makes sense. Lesson: tiny key")
    print("space = broken. Real ciphers (AES) have astronomically many keys.")
