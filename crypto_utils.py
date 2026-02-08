import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# We'll use a hardcoded key for this demo (Pre-shared Key approach)
# In a real production app, you would use Diffie-Hellman key exchange.
# This hex key must be 32 bytes (256 bits) for AES-256.
PRE_SHARED_KEY_HEX = "a1b2c3d4e5f678901234567890abcdef1234567890abcdef1234567890abcdef"
MASTER_KEY = bytes.fromhex(PRE_SHARED_KEY_HEX)

def encrypt_message(msg):
    """
    Encrypts a string message using AES-GCM.
    Returns: nonce + ciphertext (as bytes)
    """
    aesgcm = AESGCM(MASTER_KEY)
    nonce = os.urandom(12) # 12-byte unique IV for every message
    data = msg.encode('utf-8')
    ciphertext = aesgcm.encrypt(nonce, data, None)
    return nonce + ciphertext  # We prepend the nonce to the message

def decrypt_message(encrypted_data):
    """
    Decrypts bytes (nonce + ciphertext) back to string.
    """
    try:
        aesgcm = AESGCM(MASTER_KEY)
        nonce = encrypted_data[:12]      # Extract the first 12 bytes
        ciphertext = encrypted_data[12:] # The rest is the actual message
        plaintext = aesgcm.decrypt(nonce, ciphertext, None)
        return plaintext.decode('utf-8')
    except Exception as e:
        return "[Decryption Error: Data Tampered or Wrong Key]"