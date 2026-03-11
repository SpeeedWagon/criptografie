import random
import math

def simbol_jacobi(a,n):
    a%=n
    rezultat = 1
    while a!=0:
        while a%2 == 0:
            a //=2
            if n%8 in[3,5]:
                rezultat=-rezultat
        
        a, n = n, a
        if a % 4 == 3 and n%4 ==3:
            rezultat=-rezultat
        a = a % n
    
    if n == 1:
        return rezultat
    else:
        return 0

def solovay_strassen(n):
    base = random.randint(2,n-1)
    if math.gcd(base, n)>1:
        return False
    symbol = simbol_jacobi(base,n)
    power = pow(base,(n-1)//2, n)
    if power!=(symbol%n):
        return False
    return True

def is_prime(num, iter):
    prob = 1 - pow(0.25,iter)
    for i in range(0,iter):
        if not solovay_strassen(num):
            return f'The number: {num} is composite\n'
    return f'The number: {num} is prime with a probability of {prob}\n'


message = is_prime(3391,8)
print(message)
