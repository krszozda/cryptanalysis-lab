"""Hashes a password with unsalted SHA-256 (the bug). Pure Python."""
import hashlib

# the "leaked" password from a database — only its hash is public
_PASSWORD = "Summer2024!"

LEAKED_HASH = hashlib.sha256(_PASSWORD.encode()).hexdigest()


if __name__ == "__main__":
    print(f"leaked hash (sha256, no salt): {LEAKED_HASH}")
