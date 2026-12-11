"""Vaudenay attack: recovers the plaintext using only the padding oracle."""
from challenge import encrypt, padding_oracle, SECRET, BLOCK


def decrypt_block(prev: bytes, block: bytes) -> bytes:
    """Recovers D(block) XOR prev == the block's plaintext, without the key."""
    intermediate = bytearray(BLOCK)  # D(block), before XOR with prev
    recovered = bytearray(BLOCK)
    for pad_val in range(1, BLOCK + 1):
        pos = BLOCK - pad_val
        # build a forged previous block so the already-recovered bytes
        # produce padding == pad_val
        forged = bytearray(BLOCK)
        for i in range(pos + 1, BLOCK):
            forged[i] = intermediate[i] ^ pad_val
        for guess in range(256):
            forged[pos] = guess
            if padding_oracle(bytes(forged) + block):
                # careful: for pad_val==1 there may be a false hit from
                # higher-order padding — verify with a second probe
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
    # decrypt block i using block i-1 as 'prev'
    for i in range(1, len(blocks)):
        plaintext += decrypt_block(blocks[i - 1], blocks[i])
    return plaintext


if __name__ == "__main__":
    ct = encrypt()
    recovered = attack(ct)
    # strip PKCS#7 padding
    pad_len = recovered[-1]
    recovered = recovered[:-pad_len]
    print("[+] recovered plaintext:", recovered)
    assert recovered == SECRET, "does not match"
    print("[+] OK — whole plaintext decrypted with the padding oracle alone")
