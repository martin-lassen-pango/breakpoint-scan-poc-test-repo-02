from cryptography.hazmat.primitives.asymmetric import dsa
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# ruleid: cryptography-dsa
# switched to ML-DSA-44 (Dilithium2) for post-quantum-safe signatures
from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify
# generate ML-DSA keypair (secret key used as private key)
pq_public_key, pq_private_key = generate_keypair()



# ruleid: cryptography-dsa


# ok: cryptography-dsa

