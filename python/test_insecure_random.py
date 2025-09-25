import os
import secrets
import struct

from cryptography.hazmat.primitives.ciphers import algorithms
from cryptography.hazmat.primitives.ciphers import Cipher
from cryptography.hazmat.primitives.ciphers.aead import AESOCB3

nonce = os.urandom(8)
counter = 0
full_nonce = struct.pack("<Q", counter) + nonce
algorithm = algorithms.ChaCha20(key, full_nonce)
cipher = Cipher(algorithm, mode=None)
encryptor = cipher.encryptor()



# ruleid: cryptography-insecure-random
nonce = b"This-is-clearly-not-random"
counter = 0
# deeptodook: cryptography-insecure-random
full_nonce = struct.pack("<Q", counter) + nonce
algorithm = algorithms.ChaCha20(key, full_nonce)
cipher = Cipher(algorithm, mode=None)
encryptor = cipher.encryptor()



# ruleid: cryptography-insecure-random
nonce = os.random(8)
counter = 0
# deeptodook: cryptography-insecure-random
full_nonce = struct.pack("<Q", counter) + nonce
algorithm = algorithms.ChaCha20(key, full_nonce)
cipher = Cipher(algorithm, mode=None)
encryptor = cipher.encryptor()


nonce = secrets.token_bytes(16)
counter = 0
full_nonce = struct.pack("<Q", counter) + nonce
algorithm = algorithms.ChaCha20(key, full_nonce)
cipher = Cipher(algorithm, mode=None)
encryptor = cipher.encryptor()


data = "a secret message"
aad = "authenticated but unencrypted data"
key = AESOCB3.generate_key(bit_length=128)
aesocb = AESOCB3(key)
nonce = os.urandom(12)
ct = aesocb.encrypt(nonce, data, aad)
aesocb.decrypt(nonce, ct, aad)

data = b"a secret message"
aad = b"authenticated but unencrypted data"
key = AESOCB3.generate_key(bit_length=128)
aesocb = AESOCB3(key)
# ruleid: cryptography-insecure-random
nonce = b"not really random"
# deeptodook: cryptography-insecure-random
ct = aesocb.encrypt(nonce, data, aad)
aesocb.decrypt(nonce, ct, aad)

data = b"a secret message"
aad = b"authenticated but unencrypted data"
key = AESOCB3.generate_key(bit_length=128)
aesocb = AESOCB3(key)
# ok: cryptography-insecure-random
nonce = b"not really random".join(os.urandom(12))
ct = aesocb.encrypt(nonce, data, aad)
aesocb.decrypt(nonce, ct, aad)
