from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# ruleid: cryptography-dsa
pk, sk = generate_keypair()
private_key = sk

pk, sk = generate_keypair()

# ruleid: cryptography-dsa
private_key = sk

# ok: cryptography-dsa
private_key = Ed25519PrivateKey.generate()
