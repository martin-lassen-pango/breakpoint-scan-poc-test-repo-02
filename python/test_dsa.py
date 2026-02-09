from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# ok: cryptography-dsa
# Post-quantum replacement using ML-DSA (Dilithium2)
public_key, private_key = generate_keypair()

# Using ML-DSA sign/verify to demonstrate PQ-safe usage
message = b'test'
signature = sign(private_key, message)
verify(public_key, message, signature)

# ok: cryptography-dsa
private_key = Ed25519PrivateKey.generate()
