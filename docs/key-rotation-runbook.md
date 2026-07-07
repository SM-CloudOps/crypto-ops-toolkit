# Runbook: Symmetric Key Rotation

A *runbook* is a step-by-step operational procedure an engineer follows to
perform a task reliably, especially under pressure. Including one signals that
you think about running crypto in production, not just writing it. This is the
single most valuable document in this repo from a hiring perspective.

## Why rotate keys?

Keys should not live forever. Rotation limits the "blast radius" if a key is
ever exposed: the older a key is, the more data it has protected and the more
damage its compromise would cause. Most security standards (and bank internal
policy) mandate periodic rotation.

## When to rotate

- **Scheduled:** on a fixed cadence (e.g. every 90 days).
- **On-demand:** immediately if a key is suspected compromised, or when an
  employee with key access leaves.

## Pre-checks

1. Confirm you have a secure backup of the current key.
2. Confirm you have access to all systems using the key.
3. Announce a maintenance window if downtime is possible.

## Rotation procedure (this toolkit)

1. **Generate the new key**
   ```bash
   python -m cryptoops.cli genkey --out secret.key.new
   ```

2. **Re-encrypt existing data** with the new key. Decrypt each item with the
   old key, then encrypt with the new one:
   ```bash
   python -m cryptoops.cli decrypt --key secret.key     --in data.enc --out data.tmp
   python -m cryptoops.cli encrypt --key secret.key.new --in data.tmp --out data.enc
   rm data.tmp          # remove plaintext immediately
   ```

3. **Verify** you can decrypt with the new key and that the content matches the
   original (compare hashes with `cryptoops.cli hash`).

4. **Promote** the new key:
   ```bash
   mv secret.key secret.key.old
   mv secret.key.new secret.key
   ```

5. **Retire the old key.** Keep `secret.key.old` only as long as any backup
   still encrypted under it exists; then destroy it securely.

## Post-checks

- Run the integrity verification on a sample of re-encrypted data.
- Update the key's entry in your inventory with the new rotation date.
- Log who performed the rotation and when (audit trail).

## Rollback

If verification fails at step 3, do **not** promote. Discard `secret.key.new`
and investigate. The original key and data remain untouched, so there is no
data loss.

## SLA note

Define a target such as: *"Symmetric keys are rotated at least every 90 days;
emergency rotation completes within 4 hours of a suspected compromise."*
Tracking against that target is what "SLA adherence" means in practice, and it
is automated in Project 2.
