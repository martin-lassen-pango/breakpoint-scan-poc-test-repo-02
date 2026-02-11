from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# ok: cryptography-dsa
public_key, secret_key = generate_keypair()

# Strict PQ demonstration: sign and verify
message = b"example"
signed = sign(message, secret_key)
verify(message, signed, public_key)

# ok: cryptography-dsa
private_key = Ed25519PrivateKey.generate()
