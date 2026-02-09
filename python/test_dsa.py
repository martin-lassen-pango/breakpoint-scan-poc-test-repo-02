from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# ruleid: cryptography-dsa
public_key, private_key = generate_keypair()


# ok: pq-ml-dsa
public_key, private_key = generate_keypair()

# ok: cryptography-dsa
private_key = Ed25519PrivateKey.generate()
