# Cryptography Concepts — Plain-English Glossary

A quick reference for the vocabulary used throughout this toolkit.

| Term | Plain-English meaning |
|------|----------------------|
| Plaintext | The readable, original data. |
| Ciphertext | The scrambled, unreadable data. |
| Encryption | Turning plaintext into ciphertext. |
| Decryption | Turning ciphertext back into plaintext. |
| Key | The secret value that controls the scrambling. |
| Algorithm / cipher | The public method of scrambling (AES, RSA). |
| Symmetric encryption | One shared key both encrypts and decrypts. Fast. |
| Asymmetric encryption | A key *pair*: public key locks, private key unlocks. |
| Public key | Shareable; used to encrypt to you or verify your signature. |
| Private key | Secret; used to decrypt to you or create your signature. |
| Hashing | A one-way fingerprint of data; cannot be reversed. |
| Salt | Random per-item bytes added before hashing passwords. |
| Digital signature | Sign with private key, verify with public key; proves origin + integrity. |
| PKI | Public Key Infrastructure: the system of CAs and certificates that makes public keys trustworthy. |
| Certificate | A public key + identity, signed by a Certificate Authority. |
| CA | Certificate Authority: a trusted party that signs certificates. |
| TLS/SSL | The protocol that secures https:// using PKI. |
| CIA triad | Confidentiality, Integrity, Availability — the three goals of security. |

## The one distinction that trips up beginners

**Encryption is reversible with a key. Hashing is not reversible at all.**
You decrypt ciphertext; you never "de-hash" a fingerprint. Passwords are stored
as hashes precisely *because* hashing can't be reversed — so a stolen database
doesn't hand attackers the passwords directly.

## Which tool provides which CIA property

- **Confidentiality** → encryption (symmetric + asymmetric)
- **Integrity** → hashing + digital signatures
- **Availability** → not a cryptography job; handled by backups, redundancy, etc.
