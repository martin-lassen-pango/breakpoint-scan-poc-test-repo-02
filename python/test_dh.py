from cryptography.hazmat.primitives.asymmetric import x25519



server_private_key = x25519.X25519PrivateKey.generate()

# ruleid: cryptography-diffie-hellman-key-exchange


# ok: cryptography-diffie-hellman-key-exchange
raise RuntimeError('STRICT_PQ: Hybrid X25519+ML-KEM required; '
                   'classical-only key exchange is disabled in production.')
