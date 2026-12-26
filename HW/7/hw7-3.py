n, m = map(int, input("Введите размеры матрицы: ").split())
square = []

for i in range(n):

    row = list(map(int, input().split()))

    if len(row) == m:

        square.append(row)
    else:

        print("Row is bigger than matrix size!")
        raise SystemExit(1)

i, j = map(int, input().split())

for row in range(n):

    square[row][i], square[row][j] = square[row][j], square[row][i]

print()

for num in square:

    print(*num)