# This program digitally signs an email using the owner's
# private key and verifies the signature using the owner's
# public key.

import rsa

# Open a file and return its data
def file_open(file):
    with open(file, 'rb') as key_file:
        key_data = key_file.read()
    return key_data

# Load owner's private key
privkey = rsa.PrivateKey.load_pkcs1(
    file_open('privatekey.key')
)

# Open and read the email message
message = file_open('message')

# Calculate SHA-512 hash of the email
hash_value = rsa.compute_hash(message, 'SHA-512')
print("Email message read successfully.")
print("SHA-512 hash size:", len(hash_value) * 8, "bits")

# Sign the email using owner's private key
signature = rsa.sign(message, privkey, 'SHA-512')

# Save the digital signature
with open('signature_file', 'wb') as s:
    s.write(signature)
print("\nDigital signature created successfully.")
print("Signature:", signature)
print("Signature length:", len(signature), "bytes")

# Load owner's public key
pubkey = rsa.PublicKey.load_pkcs1(
    file_open('publickey.key')
)

# Read the saved digital signature
signature = file_open('signature_file')
print("\nVerifying digital signature...")

# Verify the signature against the email
try:
    rsa.verify(message, signature, pubkey)
    print("Digital Signature Verified!")
    print("Email is authentic and has not been altered.")

except rsa.VerificationError:
    print("Digital Signature Verification Failed!")
    print("Email may have been altered.")