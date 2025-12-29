def triangle_area(a, h):
    return 0.5 * a * h

def hexagon_area(a):
    h = (3 ** 0.5 / 2) * a
    return 6 * triangle_area(a, h)

a = int(input("Сторона шестиугольника: "))
print("Площадь шестиугольника:", hexagon_area(a))
def rectangle_area(a, b):
    return a * b

for i in range(1, 4):
    print("Прямоугольник {i}")
    a = int(input("Сторона 1: "))
    b = int(input("Сторона 2: "))
    print("Площадь:", rectangle_area(a, b))
