from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives.asymmetric import ec
from pqcrypto.kem.kyber768 import generate_keypair, encrypt, decrypt


# ok: cryptography-diffie-hellman-key-exchange (replaced finite-field DH)
server_public_key, server_secret_key = generate_keypair()
ciphertext, client_shared_secret = encrypt(server_public_key)
server_shared_secret = decrypt(ciphertext, server_secret_key)

# ok: cryptography-diffie-hellman-key-exchange
server_private_key = ec.generate_private_key(
    ec.SECP384R1()
)
