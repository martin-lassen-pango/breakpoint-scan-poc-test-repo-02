from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives.asymmetric import ec


parameters = dh.generate_parameters(generator=2, key_size=2048)

# ruleid: cryptography-diffie-hellman-key-exchange
server_private_key = parameters.generate_private_key()

# ok: cryptography-diffie-hellman-key-exchange
server_private_key = ec.generate_private_key(
    ec.SECP384R1()
)
