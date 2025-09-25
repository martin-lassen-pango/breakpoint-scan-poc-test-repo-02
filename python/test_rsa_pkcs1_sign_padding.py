from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding

signature = private_key.sign(
    message,
    # ok: cryptography-rsa-pkcs1-signature
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

signature = private_key.sign(
    message,
    # ruleid: cryptography-rsa-pkcs1-signature
    padding.PKCS1v15(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PKCS1v15.MAX_LENGTH
    ),
    hashes.SHA256()
)

# ruleid: cryptography-rsa-pkcs1-signature
p = padding.PKCS1v15(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PKCS1v15.MAX_LENGTH
    )

signature = private_key.sign(
    message,
    # deeptodook: cryptography-rsa-pkcs1-signature
    p,
    hashes.SHA256()
)
