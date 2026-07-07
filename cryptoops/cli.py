"""cli.py -- One command-line tool exposing every crypto operation."""

import argparse
import sys

from cryptoops import symmetric, hashing, asymmetric, signing


def main(argv=None):
    parser = argparse.ArgumentParser(prog="cryptoops",
        description="A beginner-friendly cryptographic operations toolkit.")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("genkey", help="Generate a symmetric key")
    p.add_argument("--out", required=True)

    p = sub.add_parser("encrypt", help="Encrypt a file (symmetric)")
    p.add_argument("--key", required=True)
    p.add_argument("--in", dest="infile", required=True)
    p.add_argument("--out", required=True)

    p = sub.add_parser("decrypt", help="Decrypt a file (symmetric)")
    p.add_argument("--key", required=True)
    p.add_argument("--in", dest="infile", required=True)
    p.add_argument("--out", required=True)

    p = sub.add_parser("hash", help="Print the SHA-256 hash of a file")
    p.add_argument("--in", dest="infile", required=True)

    p = sub.add_parser("verify-hash", help="Verify a file against an expected hash")
    p.add_argument("--in", dest="infile", required=True)
    p.add_argument("--expected", required=True)

    p = sub.add_parser("genpair", help="Generate an RSA key pair")
    p.add_argument("--priv", required=True)
    p.add_argument("--pub", required=True)

    p = sub.add_parser("sign", help="Sign a file with a private key")
    p.add_argument("--priv", required=True)
    p.add_argument("--in", dest="infile", required=True)
    p.add_argument("--sig", required=True)

    p = sub.add_parser("verify-sig", help="Verify a file's signature")
    p.add_argument("--pub", required=True)
    p.add_argument("--in", dest="infile", required=True)
    p.add_argument("--sig", required=True)

    args = parser.parse_args(argv)

    if args.command == "genkey":
        with open(args.out, "wb") as fh:
            fh.write(symmetric.generate_key())
        print(f"[ok] symmetric key written to {args.out}  (keep secret!)")

    elif args.command == "encrypt":
        with open(args.key, "rb") as fh:
            key = fh.read()
        symmetric.encrypt_file(key, args.infile, args.out)
        print(f"[ok] encrypted {args.infile} -> {args.out}")

    elif args.command == "decrypt":
        with open(args.key, "rb") as fh:
            key = fh.read()
        symmetric.decrypt_file(key, args.infile, args.out)
        print(f"[ok] decrypted {args.infile} -> {args.out}")

    elif args.command == "hash":
        print(hashing.hash_file(args.infile))

    elif args.command == "verify-hash":
        ok = hashing.verify_file(args.infile, args.expected)
        print("[ok] MATCH - file is intact" if ok else "[!!] MISMATCH - file changed")
        return 0 if ok else 1

    elif args.command == "genpair":
        priv, pub = asymmetric.generate_keypair()
        asymmetric.save_private_key(priv, args.priv)
        asymmetric.save_public_key(pub, args.pub)
        print(f"[ok] private key -> {args.priv}  (secret)")
        print(f"[ok] public key  -> {args.pub}   (shareable)")

    elif args.command == "sign":
        priv = asymmetric.load_private_key(args.priv)
        with open(args.infile, "rb") as fh:
            data = fh.read()
        with open(args.sig, "wb") as fh:
            fh.write(signing.sign(priv, data))
        print(f"[ok] signature written to {args.sig}")

    elif args.command == "verify-sig":
        pub = asymmetric.load_public_key(args.pub)
        with open(args.infile, "rb") as fh:
            data = fh.read()
        with open(args.sig, "rb") as fh:
            sig = fh.read()
        ok = signing.verify(pub, data, sig)
        print("[ok] VALID signature" if ok else "[!!] INVALID signature")
        return 0 if ok else 1

    return 0


if __name__ == "__main__":
    sys.exit(main())