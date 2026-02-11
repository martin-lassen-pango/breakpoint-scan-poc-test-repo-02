from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# ok: cryptography-dsa (PQ replacement)
pk, sk = generate_keypair()
msg = b"example"
sig = sign(sk, msg)
verify(pk, msg, sig)

# ok: cryptography-dsa (removed DSA parameters)
# PQ signature used instead

# ok: cryptography-dsa
private_key = Ed25519PrivateKey.generate()
