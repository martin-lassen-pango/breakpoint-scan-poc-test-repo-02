from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding

ciphertext = public_key.encrypt(
    message,
    # ok: cryptography-rsa-pkcs1-encrypt
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

ciphertext = public_key.encrypt(
    message,
    # ruleid: cryptography-rsa-pkcs1-encrypt
    padding.PKCS1v15(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PKCS1v15.MAX_LENGTH
    )
)


# ruleid: cryptography-rsa-pkcs1-encrypt
p = padding.PKCS1v15(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PKCS1v15.MAX_LENGTH
    )

ciphertext = public_key.encrypt(
    message,
    # deeptodook: cryptography-rsa-pkcs1-encrypt
    p
)
