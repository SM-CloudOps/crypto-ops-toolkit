# Crypto-Ops Toolkit

A beginner-to-intermediate **cryptographic operations** toolkit: a single
command-line tool plus a guided, hands-on lab curriculum covering the building
blocks of applied cryptography — encryption, hashing, digital signatures,
certificates, and secure password storage.

Every operation here protects one or more properties of the **CIA triad** —
the three goals of information security:

- **Confidentiality** — only authorised parties can read the data → *encryption*
- **Integrity** — data has not been tampered with → *hashing, signatures*
- **Availability** — data is reachable when needed → *handled outside crypto*

> Built as a learning project to demonstrate practical understanding of applied
> cryptography and security-operations thinking. All operations act on my own
> local files and self-generated keys — nothing here touches third-party systems.

---

## What it does

| Command | Protects | What it demonstrates |
|---------|----------|----------------------|
| `genkey` | — | Generate a symmetric key |
| `encrypt` / `decrypt` | Confidentiality | AES symmetric encryption of files |
| `hash` / `verify-hash` | Integrity | SHA-256 fingerprints & tamper detection |
| `genpair` | — | Generate an RSA public/private key pair |
| `sign` / `verify-sig` | Integrity + Authenticity | Digital signatures |

---

## Quick start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Encrypt a file with a symmetric key
python -m cryptoops.cli genkey  --out secret.key
python -m cryptoops.cli encrypt --key secret.key --in notes.txt --out notes.enc
python -m cryptoops.cli decrypt --key secret.key --in notes.enc --out notes.dec.txt

# 3. Verify a file's integrity
HASH=$(python -m cryptoops.cli hash --in notes.txt)
python -m cryptoops.cli verify-hash --in notes.txt --expected "$HASH"

# 4. Sign a document and verify the signature
python -m cryptoops.cli genpair --priv private.pem --pub public.pem
python -m cryptoops.cli sign       --priv private.pem --in notes.txt --sig notes.sig
python -m cryptoops.cli verify-sig --pub  public.pem  --in notes.txt --sig notes.sig
```

---

## Learning curriculum

Nine self-contained labs, each runnable and heavily commented. Work through them
in order — each builds on the last.

| Module | Topic | Run |
|--------|-------|-----|
| 1 | Foundations: keys vs. algorithms (Caesar cipher) | `python labs/module1_caesar.py` |
| 2 | Symmetric encryption (AES) | `python labs/module2_aes.py` |
| 3 | Hashing & integrity (SHA-256) | `python labs/module3_hashing.py` |
| 4 | Asymmetric encryption (RSA key pairs) | `python labs/module4_rsa.py` |
| 5 | Digital signatures | `python labs/module5_signatures.py` |
| 6 | PKI, certificates & TLS (OpenSSL) | `bash labs/module6_pki_tls.sh` |
| 7 | Password storage done right (salting) | `python labs/module7_passwords.py` |
| 8 | Operations: secrets & certificate inventory | `python labs/module8_operations.py` |
| 9 | Bridge to secrets management | *see docs/ and Project 2* |

---

## Tests

```bash
pytest -v
```

Seven tests assert the core guarantees: encryption round-trips, wrong keys are
rejected, hashes detect tampering, signatures catch forgery, and password salts
are unique.

---

## Project structure

```
crypto-ops-toolkit/
├── cryptoops/        # the reusable library (the engine)
│   ├── symmetric.py  # AES encrypt/decrypt
│   ├── hashing.py    # SHA-256 integrity
│   ├── asymmetric.py # RSA key pairs
│   ├── signing.py    # digital signatures
│   ├── passwords.py  # salted password hashing
│   └── cli.py        # command-line interface
├── labs/             # guided, runnable learning modules
├── tests/            # automated test suite
└── docs/             # concepts glossary + key-rotation runbook
```

---

## Security notes

- This is a **learning** project. For production, use vetted, high-level tools
  (your cloud provider's KMS, HashiCorp Vault, established TLS libraries) rather
  than assembling primitives yourself.
- Real private keys are never committed — see `.gitignore`.
- The included key-rotation runbook (`docs/key-rotation-runbook.md`) reflects
  how these primitives are operated safely over time.

## Roadmap

This is **Project 1** of a two-part series. **Project 2 — Enterprise Secrets &
PKI Operations** builds on these fundamentals with HashiCorp Vault, AWS KMS,
auto-unseal, ACME certificate automation, RBAC/ACLs, CI/CD, and monitoring.

## License

MIT — see [LICENSE](LICENSE)s.
