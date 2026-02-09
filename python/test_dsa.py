# Post-quantum ML-DSA (Dilithium2) for signatures
from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# ok: cryptography-dsa (replaced with ML-DSA-44)
pk, sk = generate_keypair()


# ok: cryptography-dsa (ML-DSA sign/verify example)
message = b'test'
sig = sign(message, sk)
verify(message, sig, pk)

# ok: cryptography-dsa
private_key = Ed25519PrivateKey.generate()
