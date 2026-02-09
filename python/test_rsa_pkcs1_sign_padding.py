from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding

signature = private_key.sign(
    message,
    # ok: cryptography-rsa-pkcs1-signature
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA512()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA512()
)

signature = private_key.sign(
    message,
    # ruleid: cryptography-rsa-pkcs1-signature
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA512()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA512()
)

# ruleid: cryptography-rsa-pkcs1-signature
p = padding.PSS(
        mgf=padding.MGF1(hashes.SHA512()),
        salt_length=padding.PSS.MAX_LENGTH
    )

signature = private_key.sign(
    message,
    # deeptodook: cryptography-rsa-pkcs1-signature
    p,
    hashes.SHA512()
)
