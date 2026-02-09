from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives.asymmetric import ec


from pqcrypto.kem.kyber768 import generate_keypair, encrypt, decrypt

# ok: post-quantum-mlkem768-key-establishment
server_public_key, server_secret_key = generate_keypair()

# ok: cryptography-diffie-hellman-key-exchange
server_private_key = ec.generate_private_key(
    ec.SECP384R1()
)
