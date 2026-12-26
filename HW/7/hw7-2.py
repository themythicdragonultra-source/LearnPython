n = int(input("Введите количество строк: "))

square = []

for i in range(n):

    row = list(map(int, input().split()))
    square.append(row)

for j in range(n):

    square[j][j], square[n - j - 1][j] = square[n - j - 1][j], square[j][j]

print()

for num in square:

    print(*num)



