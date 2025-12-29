def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
def subtract_fractions(A, B, C, D):
    numerator = A * D - B * C
    denominator = B * D
    g = gcd(abs(numerator), denominator)
    return numerator // g, denominator // g
A = int(input())
B = int(input())
C = int(input())
D = int(input())
num, den = subtract_fractions(A, B, C, D)
print("result:", num, "/", den)

def divisors(n):
    for i in range(1, n + 1):
        if n % i == 0:
            print(i, end=' ')
    print()
n = int(input())
divisors(n)

