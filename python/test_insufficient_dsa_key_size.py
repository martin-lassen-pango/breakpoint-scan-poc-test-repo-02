from cryptography.hazmat import backends
from cryptography.hazmat.primitives.asymmetric import dsa
from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify

# ok: insufficient-dsa-key-size
dsa.generate_private_key(key_size=2048,
                         backend=backends.default_backend())

# ok: insufficient-dsa-key-size
dsa.generate_private_key(2048,
                         backend=backends.default_backend())

# ok: insufficient-dsa-key-size
# strict PQ: replace DSA-1024 with ML-DSA (Dilithium2) keypair
pubkey1, seckey1 = generate_keypair()

# ok: insufficient-dsa-key-size
# strict PQ: replace DSA-1024 with ML-DSA (Dilithium2) keypair
pubkey2, seckey2 = generate_keypair()
