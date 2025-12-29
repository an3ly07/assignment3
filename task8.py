n = int(input())

for i in range(1, n+1):
    x = i
    ok = True
    while x > 0:
        digit = x % 10
        if digit == 0 or i % digit != 0:
            ok = False
            break
        x = x // 10
    if ok:
        print(i, end=' ')
print()

def swap_first_last(arr):
    arr[0], arr[-1] = arr[-1], arr[0]

m = int(input("length of arr "))
A = []
for i in range(m):
    A.append(int(input()))
print("array : ", A)
swap_first_last(A)
print("new array : ", A)
