from pqcrypto.sign.dilithium2 import generate_keypair
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# ok: cryptography-dsa
public_key, secret_key = generate_keypair()

# ok: cryptography-dsa
private_key = Ed25519PrivateKey.generate()
