import hashlib
str1 = input("Enter a String:")
hash1 = hashlib.sha256(str1.encode()).hexdigest()
print ("Hash:", hash1)

str2 = input("Enter String Again:")
hash2 = hashlib.sha256(str2.encode()).hexdigest()
print ("Hash:", hash2)

if hash1 == hash2:
  print ('Integrity of string verified.')
else:
  print ('String has been tampered with.')