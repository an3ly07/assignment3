def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    return a * b // gcd(a, b)

a = int(input())
b = int(input())
print("GCD:", gcd(a, b))
print("LCM:", lcm(a, b))

def quadrilateral_area(a, b, c, d, p):
    p1 = (a + b + p) / 2
    s1 = (p1 * (p1 - a) * (p1 - b) * (p1 - p)) ** 0.5

    p2 = (c + d + p) / 2
    s2 = (p2 * (p2 - c) * (p2 - d) * (p2 - p)) ** 0.5

    return s1 + s2


a = int(input())
b = int(input())
c = int(input())
d = int(input())
p = int(input())

area = quadrilateral_area(a, b, c, d, p)
print(area)

