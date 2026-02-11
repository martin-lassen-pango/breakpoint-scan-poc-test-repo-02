from cryptography.hazmat.primitives.asymmetric import dh
from pqcrypto.sign.dilithium2 import generate_keypair, sign, verify


parameters = dh.generate_parameters(generator=2, key_size=2048)

# ruleid: cryptography-diffie-hellman-key-exchange
server_private_key = parameters.generate_private_key()

# ok: pq-signature-ml-dsa
public_key, secret_key = generate_keypair()
msg = b"example"
signed = sign(msg, secret_key)
verified_msg = verify(signed, public_key)
