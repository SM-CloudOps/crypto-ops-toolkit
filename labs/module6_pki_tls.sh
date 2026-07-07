#!/usr/bin/env bash
# MODULE 6 -- PKI, certificates, and TLS, using the real OpenSSL tool.
#
# Run me:   bash labs/module6_pki_tls.sh
#
# A CERTIFICATE is a public key plus identity information ("this key belongs to
# example.com"), digitally SIGNED by a trusted Certificate Authority (CA). Your
# browser trusts a website because it trusts the CA that signed the site's cert.
# The whole trust system of CAs, certificates, and keys is called PKI
# (Public Key Infrastructure). TLS is the protocol that uses it to put the
# padlock on https:// sites.
#
# OpenSSL is THE command-line tool crypto-operations professionals use daily.

set -e
echo "=== 1. Generate our own private key ==="
openssl genrsa -out lab_private.pem 2048
echo

echo "=== 2. Create a SELF-SIGNED certificate (we act as our own CA) ==="
# In production a real CA signs this. Self-signed is perfect for learning/testing.
openssl req -new -x509 -key lab_private.pem -out lab_cert.pem -days 365 \
  -subj "/C=CA/ST=Ontario/L=Toronto/O=LearningLab/CN=localhost"
echo "Created lab_cert.pem (valid 365 days)."
echo

echo "=== 3. Inspect the certificate we just made (what ops teams read) ==="
openssl x509 -in lab_cert.pem -noout -subject -issuer -dates
echo

echo "=== 4. Show the certificate fingerprint (SHA-256) ==="
openssl x509 -in lab_cert.pem -noout -fingerprint -sha256
echo
echo "Done. In your browser, click the padlock on any https site -> the"
echo "certificate details you see are exactly these fields: subject, issuer,"
echo "validity dates, and fingerprint. You now read certificates like an"
echo "operations engineer. (Clean up: rm lab_private.pem lab_cert.pem)"
