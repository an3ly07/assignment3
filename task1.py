zaproc = input()
def geometarea(shape):
    if shape == "square":
        a = int(input())
        return a * a
    elif shape == "rectangle":
        a = int(input())
        b = int(input())
        return a * b
    elif shape == "triangle":
        a = int(input())
        h = int(input())
        return 0.5 * a * h
    elif shape == "circle":
        r = int(input())
        return 3.14 * r * r

print( "result: " , geometarea(zaproc))

def sum_and_mean(arr):
    total = 0
    count = 0
    for num in arr:
        total += num
        count += 1
    mean = total / count
    return total, mean

def input_array():
    arr = []
    while True:
        s = input()
        if s == "":
            break
        arr.append(int(s))
    return arr

print("array 1 :")
array1 = input_array()
print("array 2 :")
array2 = input_array()
print("array 3 :")
array3 = input_array()

print(sum_and_mean(array1))
print(sum_and_mean(array2))
print(sum_and_mean(array3))
