from cryptography.hazmat import backends
from cryptography.hazmat.primitives.asymmetric import dsa
from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify

# ok: insufficient-dsa-key-size
dsa.generate_private_key(key_size=2048,
                         backend=backends.default_backend())

# ok: insufficient-dsa-key-size
dsa.generate_private_key(2048,
                         backend=backends.default_backend())

# ruleid: insufficient-dsa-key-size
generate_keypair()

# ruleid: insufficient-dsa-key-size
generate_keypair()
