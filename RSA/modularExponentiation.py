#quick exponentiation
def modexp(a,b,n):
    if b == 0:
      return 1
    if b%2 == 0:
      return modexp(a*a % n,b/2,n)
    return (a*modexp(a,b-1,n) % n)
#mainline
print ("... Amazing Modulus Exponentiation Calculator ...")
base = int(input ("Enter the base:"))
exp = int(input("Enter the exponent:"))
modulus = int(input("Enter the modulus:"))
result = modexp (base,exp,modulus)
print ("The result is " + str(result))