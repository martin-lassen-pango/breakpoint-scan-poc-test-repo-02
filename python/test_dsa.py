from cryptography.hazmat.primitives.asymmetric import dsa
from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify

# ruleid: cryptography-dsa
private_key = dsa.generate_private_key(
    key_size=1024,
)

params = dsa.generate_parameters(2048)

# ruleid: cryptography-dsa
private_key = params.generate_private_key()

# ok: cryptography-dsa
public_key, private_key = generate_keypair()
