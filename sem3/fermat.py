import random
import math

def test_fermat(n, iter):
    for i in range(iter):
        h = random.randint(2, n-2)
        if pow(h,n-1,n) != 1:
            return False
    return True

print('#######Fermat#########')
print(test_fermat(1324121,7))
print(test_fermat(3324121,7))
print(test_fermat(14524123,7))
print(test_fermat(74111,7))
print(test_fermat(561,7))

def test_MillerRabin(n, iter):
    if n in [0,1]: return False
    if n==2: return True
    if n%2 == 0: return False
    t = n-1; s=0
    while (t%2==0): t = t//2; s=s+1
    for _ in range(iter):
        b = random.randint(2,n-2)
        if math.gcd(b,n) != 1: return False
        p = pow(b,t,n)
        if p==1:continue
        x = s
        while s>0:
            if p== n-1:break
            if p==1: return False
            p = (p*p)%n
            s-=1
        if p != n-1:return False
    return True

print('#######Miller-Rabin#########')
print(test_MillerRabin(1324121,7))
print(test_MillerRabin(3324121,7))
print(test_MillerRabin(14524123,7))
print(test_MillerRabin(74111,7))
print(test_MillerRabin(561,7))