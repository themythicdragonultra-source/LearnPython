n = int(input("Введите количество строк: "))
square = []

for i in range(n):

    row = list(map(int, input().split()))
    square.append(row)

for i in range(n):
    for j in range(i, i + 1):
        square[i][n - j - 1] = 0

print(square)