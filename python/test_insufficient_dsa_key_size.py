"""STRICT_PQ: Python test - replace DSA with ECDSA + Dilithium2."""
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes
from pqcrypto.sign.dilithium2 import (
    generate_keypair,
    sign as pq_sign,
    verify as pq_verify,
)

# Legacy DSA generation disabled in STRICT_PQ. Use hybrid sign/verify instead.

def gen_legacy_dsa_disallowed():
    raise RuntimeError("Legacy DSA key generation disabled in STRICT_PQ")


def sign_hybrid(data: bytes):
    # ECDSA: secp256r1 + SHA-256
    ecdsa_priv = ec.generate_private_key(ec.SECP256R1())
    ecdsa_sig = ecdsa_priv.sign(data, ec.ECDSA(hashes.SHA256()))
    ecdsa_pub = ecdsa_priv.public_key()

    # ML-DSA: Dilithium2
    pq_sk, pq_pk = generate_keypair()
    pq_sig = pq_sign(pq_sk, data)

    return {
        "ecdsa_pub": ecdsa_pub,
        "ecdsa_sig": ecdsa_sig,
        "pq_pk": pq_pk,
        "pq_sig": pq_sig,
    }


def verify_hybrid(data: bytes, bundle: dict) -> bool:
    # Verify BOTH components per STRICT_PQ enforcement
    bundle["ecdsa_pub"].verify(
        bundle["ecdsa_sig"], data, ec.ECDSA(hashes.SHA256())
    )
    pq_verify(bundle["pq_pk"], data, bundle["pq_sig"])
    return True

# ok: insufficient-dsa-key-size
# This module replaces DSA usage with a PQ-safe hybrid signature.

if __name__ == "__main__":
    sample = b"test-message"
    bundle = sign_hybrid(sample)
    assert verify_hybrid(sample, bundle) is True
