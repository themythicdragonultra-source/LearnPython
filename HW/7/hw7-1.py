n, m = map(int, input("Введите размеры матрицы: ").split())

data = []
result = []

for i in range(n):

    row = list(map(int, input().split()))

    if len(row) == m:

        data.append(row)
    else:

        print("Row is bigger than matrix size!")
        raise SystemExit(1)

for i in range(m):

    result.extend([0] * n)

for i in range(n):

    for j in range(m):

        result[j][n - i - 1] = data[i][j]

for num in result:

    print(*result)



