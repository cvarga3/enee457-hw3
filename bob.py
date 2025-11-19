from Crypto.Random import get_random_bytes

key = get_random_bytes(16)  # 128-bit AES key
with open("key.bin", "wb") as f:
    f.write(key)