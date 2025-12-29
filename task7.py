def triangle_area(a, b):
    return 0.5 * a * b
def rectangle_area(a, b):
    return a * b
def quadrilateral_with_right_angle(X, Y, Z, T):
    return triangle_area(X, Y) + rectangle_area(Z, T)
X = int(input())
Y = int(input())
Z = int(input())
T = int(input())
area = quadrilateral_with_right_angle(X, Y, Z, T)
print("area:", area)

def to_10_digit_octal(n):
    code = ""
    for _ in range(10):
        code = str(n % 8) + code
        n = n // 8
    return code
n = int(input())
print(to_10_digit_octal(n))

