import sys

n, m = map(int, input("Введите размеры матрицы: ").split())

square = []
summ = 0

for i in range(n):

    row = list(map(int, input().split()))

    if len(row) == m:
        square.append(row)
    else:
        print("Row is bigger than matrix size!")
        sys.exit(1)

for i in range(n):
    if i % 2 == 0:
        for j in range(m):
            summ += square[i][j]

print(summ)