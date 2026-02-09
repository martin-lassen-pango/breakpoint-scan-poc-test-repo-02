"""Tests for STRICT_PQ-compliant hybrid signatures (ECDSA + Dilithium)."""

import pytest
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, dsa
from pqcrypto.sign import dilithium2

# Classical component (ECDSA)
ecdsa_private_key = ec.generate_private_key(ec.SECP256R1())

# PQ component (Dilithium)
pq_sk, pq_pk = dilithium2.generate_keypair()

# Example hybrid sign/verify (both components required)
message = b'hybrid test message'

# ECDSA sign and verify
ecdsa_signature = ecdsa_private_key.sign(
    message, ec.ECDSA(hashes.SHA256())
)
ecdsa_public_key = ecdsa_private_key.public_key()
ecdsa_public_key.verify(
    ecdsa_signature, message, ec.ECDSA(hashes.SHA256())
)

# Dilithium sign and verify (verify returns the original message on success)
pq_signed = dilithium2.sign(message, pq_sk)
assert dilithium2.verify(pq_signed, pq_pk) == message

# Explicitly reject legacy DSA (STRICT_PQ)
with pytest.raises(RuntimeError):
    dsa.generate_private_key(key_size=1024)

with pytest.raises(RuntimeError):
    dsa.generate_parameters(2048)
