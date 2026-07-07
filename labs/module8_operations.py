"""
MODULE 8 -- Thinking like a crypto-operations engineer.

Run me:   python labs/module8_operations.py

Modules 1-7 taught the primitives. Operations is about running them safely over
time: Where are keys stored? Who can access them? When are they rotated? How do
we know a certificate is about to expire BEFORE it takes a service down?

This lab does two operational things:
  1. Reads secrets from the ENVIRONMENT, not hardcoded in source (rule #1 of
     not leaking credentials to GitHub).
  2. Builds a tiny "certificate inventory" that flags certs expiring soon --
     a real task that prevents outages, and a preview of Project 2.
"""

import os
from datetime import date, timedelta


def get_secret(name: str) -> str:
    """Read a secret from an environment variable, never from code."""
    value = os.environ.get(name)
    if value is None:
        return f"<{name} not set -- in real ops this comes from a vault>"
    return value


def check_certificate_inventory(certs, warn_days=30):
    """certs = list of (name, expiry_date). Flag any expiring within warn_days."""
    today = date.today()
    threshold = today + timedelta(days=warn_days)
    report = []
    for name, expiry in certs:
        if expiry < today:
            status = "EXPIRED"
        elif expiry <= threshold:
            status = "RENEW SOON"
        else:
            status = "ok"
        report.append((name, expiry.isoformat(), status))
    return report


if __name__ == "__main__":
    print("=== 1. Secrets from environment, not source code ===")
    print("DB_PASSWORD =", get_secret("DB_PASSWORD"))
    print("(Try:  DB_PASSWORD=hunter2 python labs/module8_operations.py )\n")

    print("=== 2. Certificate inventory with expiry warnings ===")
    today = date.today()
    sample = [
        ("api.internal.bank",   today + timedelta(days=200)),
        ("login.bank.example",  today + timedelta(days=12)),   # renew soon!
        ("old.legacy.service",  today - timedelta(days=3)),    # already expired!
    ]
    print(f"{'certificate':<24}{'expires':<14}status")
    print("-" * 50)
    for name, expiry, status in check_certificate_inventory(sample):
        print(f"{name:<24}{expiry:<14}{status}")
    print("\nCatching 'RENEW SOON' before it becomes 'EXPIRED' is how ops teams")
    print("meet their SLAs and avoid outages. Project 2 automates this fully.")
