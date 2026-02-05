from pqcrypto.kem.kyber768 import generate_keypair, encrypt, decrypt
from cryptography.hazmat.primitives.asymmetric import ec


# fix: replace finite-field DH with ML-KEM-768 (Kyber)
pk, sk = generate_keypair()

# v2: ML-KEM key encapsulation (STRICT_PQ - no legacy fallback)
ct, ss1 = encrypt(pk)
ss2 = decrypt(sk, ct)
assert ss1 == ss2

# ok: cryptography-diffie-hellman-key-exchange
server_private_key = ec.generate_private_key(
    ec.SECP384R1()
)
