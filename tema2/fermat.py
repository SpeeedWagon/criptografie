import random

def test_fermat(n, iter):
    for i in range(iter):
        h = random.randint(2, n-2)
        if pow(h,n-1,n) != 1:
            return False
    return True

print(test_fermat(1324121,7))
print(test_fermat(3324121,7))
print(test_fermat(14524123,7))
print(test_fermat(74111,7))