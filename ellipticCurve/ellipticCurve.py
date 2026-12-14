# This program produces two large number keys
# based upon JacksonInfoSec
# https://github.com/jacksoninfosec/elliptic-curves/blob/main/ec_basepoint.py

# reduces a number in a modulus
def reduce_modp(x):
        return x % p
# tells whether two numbers are equal in a mod
def equal_modp(x,y):
        return reduce_modp(x - y) == 0
# finds the inverse of a number in a mod
def inverse_modp(x):
        if reduce_modp(x) == 0:
            return None
        return pow(x, p-2, p)
# adds two points on the elliptic curve
def addition(P1,P2):
        if P1 == INF_POINT:
            return P2
        if P2 == INF_POINT:
            return P1
        (x1,y1) = P1
        (x2,y2) = P2
        if equal_modp(x1,x2) and equal_modp(y1,-y2):
            return INF_POINT
        if equal_modp(x1,x2) and equal_modp(y1,y2):
            u = reduce_modp((3*x1*x1 + a) * inverse_modp(2 * y1))
        else:
            u = reduce_modp((y1 - y2) * inverse_modp(x1 - x2))
        v = reduce_modp(y1 - u * x1)
        x3 = reduce_modp(u * u - x1 - x2)
        y3 = reduce_modp(-u * x3 - v)
        return (x3,y3)
# finds the multiple of a number on the elliptic curve
def multiple (k, P):
        Q = INF_POINT
        if k == 0:
            return Q
        while k != 0:
            if k & 1 == 1:
                Q = addition(Q,P)
            P = addition(P,P)
            k >>= 1
        return Q
# determines if a point is on the elliptic curve
def is_point_on_curve (x,y):
        return equal_modp(y * y, x * x * x + a * x + b)

#mainline
#Builds the Elliptic Curve Parameters and Generating Point
INF_POINT = None
choice = int(input("Do you want to build small[1] or big[2]?"))
akey = int(input("What is the private key for Alice? "))
bkey = int(input("what is the private key for Bob? "))

if choice == 2:
    p =  26959946667150639794667015087019630673557916260026308143510066298881
    a =  -3
    b =  18958286285566608000408668544493926415504680968679321075787234672564
    Gx = 19277929113566293071110308034699488026831934219452440156649784352033
    Gy = 19926808758034470970197974370888749184205991990603949537637343198772
else:
    p = 19
    a = 2
    b = 7
    Gx = 11
    Gy = 7
G = (Gx,Gy)

#Prints Elliptic Curve and Generating Point
print ("p = ", p)
print ("a = ", a)
print ("b = ", b)
print ("Gx = ", Gx)
print ("Gy = ", Gy)

#Publish Public Key
product = akey*bkey
Q = multiple(product,G)
print ("Keys are", is_point_on_curve(Q[0],Q[1]), "verified")
print("The public key is ...")
print("x =", Q[0])
print("y =", Q[1])