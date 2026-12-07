# Detecting Steganography in Text
#Variable Declarations
#try cipherText = ' act logon safe  to home bad catch or upon it!'
print("The program will detect if there is a hidden message.")
print("If so, do not forward the message.")
cipherText = input('Enter Cipher Text:')
numChar = len(cipherText)
print('Characters Detected: ' + str(numChar))
curChar = 0
key = 2
plaintext = ''
endpt = int(numChar/2)

for key in range(2,endpt):
   curChar = key - 1
   while curChar < numChar:
      plaintext += cipherText[curChar]
      curChar += key
   print ('Key # ' + str(key) + ': ' + plaintext)
   plaintext = ''

print ('Detection Program Ending … ')

