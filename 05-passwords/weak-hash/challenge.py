"""Hashuje hasło niesolonym SHA-256 (błąd). Czysty Python."""
import hashlib

# hasło "wyciekłe" w bazie — tylko jego hash jest jawny
_PASSWORD = "Summer2024!"

LEAKED_HASH = hashlib.sha256(_PASSWORD.encode()).hexdigest()


if __name__ == "__main__":
    print(f"wyciekly hash (sha256, bez soli): {LEAKED_HASH}")
