n = int(input("Введите количество строк: "))

square = []
summ = 0

for i in range(n):

    row = list(map(int, input().split()))
    square.append(row)

for i in range(n):
    for j in range(i, i + 1):
        summ += square[i][j]

print(summ)