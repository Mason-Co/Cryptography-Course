import hashlib

path = r'file1.txt'
print('Reading in File 1 ...')

with open(path, 'rb') as opened_file:
    content = opened_file.read()
hash1 = hashlib.sha256(content).hexdigest()

print("Hash:", hash1)

path = r'file2.txt'
print('Reading in File 2 ...')

with open(path, 'rb') as opened_file:
    content = opened_file.read()
hash2 = hashlib.sha256(content).hexdigest()

print("Hash:", hash2)
if hash1 == hash2:
    print('Integrity of File Verified.')
else:
    print('File has been Tampered With.')