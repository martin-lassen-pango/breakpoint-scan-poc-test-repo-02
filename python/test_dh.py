from pqcrypto.kem.kyber768 import generate_keypair, encrypt, decrypt
from cryptography.hazmat.primitives.asymmetric import ec


# ok: cryptography-diffie-hellman-key-exchange
server_public_key, server_secret_key = generate_keypair()
ciphertext, shared_secret_client = encrypt(server_public_key)
shared_secret_server = decrypt(ciphertext, server_secret_key)

# ok: cryptography-diffie-hellman-key-exchange
server_private_key = ec.generate_private_key(
    ec.SECP384R1()
)
