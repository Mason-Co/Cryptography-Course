#This code originally written by Keira Lindgren Hatch in 2023
#Updated by Jonathan Zderad in 2026
import rsa

(pubkey, privkey) = rsa.newkeys(2048)
print("Key Information  :",privkey)
messageInput = input("Enter your message: ")
message = messageInput.encode('utf-8')
print("Encoded message  : ", message)
crypto = rsa.encrypt(message, pubkey)
print("Encrypted message: ", crypto)
decrypt = rsa.decrypt(crypto, privkey)
print("Decrypted message: ", decrypt)
text = decrypt.decode()
print("Decrypted text   : ", text)