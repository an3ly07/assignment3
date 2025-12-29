def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def divide_fractions(A, B, C, D):
    numerator = A * D
    denominator = B * C
    g = gcd(numerator, denominator)
    return numerator // g, denominator // g

A = int(input())
B = int(input())
C = int(input())
D = int(input())

num, den = divide_fractions(A, B, C, D)
print("Результат:", num, "/", den)
 
def point_in_circle(x, y, R):
    return x**2 + y**2 <= R**2

R = int(input("Радиус круга: "))

points = []
for i in range(3):
    x = int(input(f"Точка {i+1} x: "))
    y = int(input(f"Точка {i+1} y: "))
    points.append((x, y))

count = 0
for p in points:
    if point_in_circle(p[0], p[1], R):
        count += 1

print("Количество точек внутри круга:", count)
