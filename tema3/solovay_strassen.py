import random

def simbol_jacobi(a,n):
    a%=n
    rezultat = 1
    while a!=0:
        while a%2 == 0:
            a //=2
            