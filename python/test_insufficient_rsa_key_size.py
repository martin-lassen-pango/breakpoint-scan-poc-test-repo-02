"""Post-quantum remediation: enforce STRICT_PQ mode for RSA tests."""
import os
from cryptography.hazmat import backends
from cryptography.hazmat.primitives.asymmetric import rsa

MIN_RSA_KEY_SIZE = 3072
size = int(os.getenv("KEY_SIZE", str(MIN_RSA_KEY_SIZE)))
if size < MIN_RSA_KEY_SIZE:
    raise ValueError(f"STRICT_PQ: RSA keys must be >= {MIN_RSA_KEY_SIZE} bits")


rsa.generate_private_key(public_exponent=65537,
# ok: insufficient-rsa-key-size
                         key_size=MIN_RSA_KEY_SIZE,
                         backend=backends.default_backend())

rsa.generate_private_key(65537,
# ok: insufficient-rsa-key-size
                         MIN_RSA_KEY_SIZE,
                         backends.default_backend())
rsa.generate_private_key(public_exponent=65537,
# ok: insufficient-rsa-key-size
                         key_size=size,
                         backend=backends.default_backend())

rsa.generate_private_key(65537,
# ok: insufficient-rsa-key-size
                         MIN_RSA_KEY_SIZE,
                         backends.default_backend())

rsa.generate_private_key(public_exponent=65537,
# ok: insufficient-rsa-key-size
                         key_size=MIN_RSA_KEY_SIZE,
                         backend=backends.default_backend())

rsa.generate_private_key(65537,
# ok: insufficient-rsa-key-size
                         MIN_RSA_KEY_SIZE,
                         backends.default_backend())
