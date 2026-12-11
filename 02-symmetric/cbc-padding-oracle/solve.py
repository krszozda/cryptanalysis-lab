"""Atak Vaudenaya: odzyskuje tekst jawny używając tylko wyroczni paddingu."""
from challenge import encrypt, padding_oracle, SECRET, BLOCK


def decrypt_block(prev: bytes, block: bytes) -> bytes:
    """Odzyskuje D(block) XOR prev == tekst jawny bloku, bez klucza."""
    intermediate = bytearray(BLOCK)  # D(block), zanim XOR z prev
    recovered = bytearray(BLOCK)
    for pad_val in range(1, BLOCK + 1):
        pos = BLOCK - pad_val
        # zbuduj falszywy blok poprzedni tak, by juz odzyskane bajty
        # dawaly padding == pad_val
        forged = bytearray(BLOCK)
        for i in range(pos + 1, BLOCK):
            forged[i] = intermediate[i] ^ pad_val
        for guess in range(256):
            forged[pos] = guess
            if padding_oracle(bytes(forged) + block):
                # ostroznosc: dla pad_val==1 moze istniec falszywy trafiony
                # padding wyzszego rzedu — weryfikujemy druga probka
                if pad_val == 1:
                    probe = bytearray(forged)
                    probe[pos - 1] ^= 0xFF
                    if not padding_oracle(bytes(probe) + block):
                        continue
                intermediate[pos] = guess ^ pad_val
                recovered[pos] = intermediate[pos] ^ prev[pos]
                break
    return bytes(recovered)


def attack(ct: bytes) -> bytes:
    blocks = [ct[i:i + BLOCK] for i in range(0, len(ct), BLOCK)]
    plaintext = b""
    # blok i deszyfrujemy, uzywajac bloku i-1 jako 'prev'
    for i in range(1, len(blocks)):
        plaintext += decrypt_block(blocks[i - 1], blocks[i])
    return plaintext


if __name__ == "__main__":
    ct = encrypt()
    recovered = attack(ct)
    # usun padding PKCS#7
    pad_len = recovered[-1]
    recovered = recovered[:-pad_len]
    print("[+] odzyskany tekst jawny:", recovered)
    assert recovered == SECRET, "nie zgadza sie"
    print("[+] OK — caly tekst odszyfrowany sama wyrocznia paddingu")
