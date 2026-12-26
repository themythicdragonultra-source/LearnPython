# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

#=======================================================================
# LESSON 1
#=======================================================================

# "abcde" - str()
# 12 - int()
# 12.6 - float()
# True/False - bool
# None

# комментарии

# a = int(input())

# == - равно ли

# if a % 2 == 0:
#     b = a + 5
#     a += 5
#     print("Четное")
# elif a > 15:
#     print("Число больше 15")
# else:
#     print("Не подходит")

# a = int(input())
# while a != 0:
#     print(a)
#     a -= 1

# count = 30
# while True:
#     print(count)
#     if 100 > count > 200:
#         count = 50
#         continue # он пропускает один шаг цикла в котором находится
#         # break  # Выходит из цикла
#     count += 1

# for i in # где мы смотрим:
#     # тело цикла

# for i in range(1, 10):
#     print(i)

# s = "Привет"
# for i in s:
#     if i == "П":
#         continue
#     else:
#         print(i)

# while True:
#     a = int(input())
#     b = int(input())
#     result = a+b
#     print(result)
#     print("Завершить ввод?")
#     c = input()
#     if (c == "y") or (c == "Y"):
#         break

#=======================================================================
# LESSON 2
#=======================================================================

# arr = [0, 1, 2, 3, 4]
# print(arr[4])
# print(arr[-1])
# arr = []
# arr = list()
# arr = [0] * 5
# print(arr)
# for i in arr:
#     print(i)

# 1)
# n = int(input())
# arr = list(range(1, n + 1))
# print(*arr)

# 2)
# x, d, n = map(int, input().split())
# arr = []
# for i in range(n):
#     arr.append(x + i * d)
# print(*arr)

# 3)
# k, n = map(int, input("Введите k и n: ").split())
# if (k > 0) and (k <= 30) and (n > 0) and (n <= 30):
#     l = []
#     for i in range(n, 0, -1):
#         l.append(k ** i)
#     print(*l)
# else:
#     print("n,k не взходят в 0 < n,k <= 30")

# 4)
# n = int(input())
# arr = [1, 1]
# for i in range(2, n):
#     arr.append(arr[i - 1] + arr[i - 2])
# print(*arr)

# for i in range(5, 0, -1)

#=======================================================================
# LESSON 3
#=======================================================================

# import random
#
# x = random.randint(1,100)

# from random import randint
# x = randint(1,100)

# import random as rnd
# x = rnd.randint(1,100)
# from random import randint

# 1)
# from random import randint


# a, b, n = map(int, input().split())

# arr = []
# for i in range(n):
#     arr.append(randint(a, b))
# count = 0
# for el in arr:
#     des9t = el // 10 % 10
#     if des9t % 2 == 0:
#         count = count + 1

# print(*arr)
# print(count)

# min()
# max()
# len() - определяет длину всего (строки,массива, ...)

# 2)
# n = int(input())
# arr = list(map(int, input().split()))

# even_pos = []
# for el in arr:
#     if el > 0 and el % 2 == 0:
#         even_pos.append(el)

# if len(even_pos) == 0:
#     print(-1, -1)
# else:
#     print(min(even_pos), max(even_pos))

# 3)
# n = int(input())
# arr = list(map(int, input().split()))

# best_val = cur_val = arr[0]
# best_len = cur_len = 1

# for i in range(1, n):
#     if arr[i] == arr[i - 1]:
#         cur_len = cur_len + 1
#     else:
#         if cur_len > best_len:
#             best_val = cur_val
#             best_len = cur_len
#         cur_val = arr[i]
#         cur_len = 1
# print(best_val, best_len)

# arr = [1, 2, 3, 4, 5, 6]

# new_arr = arr[::1]
# print(*new_arr)

# 4)
# n = int(input())
# arr = list(map(int, input().split()))
# print(*arr[::-1])

# 5)
# n = int(input())
# arr = list(map(int, input().split()))

# result = []
# zeros = 0

# for el in arr:
#     if el == 0:
#         zeros = zeros + 1
#     else:
#         flag = False
#         for y in result:
#             if el == y:
#                 flag = True
#                 break
#         if flag:
#             zeros = zeros + 1
#         else:
#             result.append(el)

# for i in range(zeros):
#     result.append(0)
# print(*result)

# 6)
# n = int(input())
# arr = list(map(int, input().split()))

# r = int(input())
# r = r % n
# print(r)

# arr = arr[r:] + arr[:r]
# print(*arr)

#=======================================================================
# LESSON 4
#=======================================================================

# 1)
# print(len(set(input().split())))

# 2)
# print(len(set(input().split()) & set(input().split())))

# 3)
# rb = set(input("Введите имена (робототехника): ").split())
# pr = set(input("Введите имена (програмирование): ").split())
# # print(result1)

# # flag = True
# # for i in rb:
# #    if i not in pr:
# #      flag=False
# #         break

# print("Оба кружка:", rb & pr)
# print("Робототехника - часть програмирования:", rb.issubset(pr))
# print("Ходят куда-то:", rb | pr)

# 4)
# 1 = set(input().lower())
# 2 = set(input().lower())

# print(1 - 2)
# print(1 & 2)
# print(len(1), len(2))

# 5)
# n = int(input())
# mass = list(map(int, input().split()))
# temp = set()
# for i in mass:
#     temp.add(i)
# print(*temp)

# Updated (5) from Lesson 3:
# n = int(input())
# mass = list(map(int, input().split()))

# temp = set()
# for el in mass:
#     if el != 0:
#         temp.add(el)

# temp = list(temp)
# for i  in range(len(mass) - len(temp)):
#     temp.append(0)

# print(*temp)

#=======================================================================
# LESSON 5
#=======================================================================

# a = 5
# b = 6

# print(ord("я"))

# 1)
# text = list(input())
# shift, lap = map(int, input().split())
# result = ""

# for _ in range(lap):
#     for i in range(len(text)):
#         if "a" <= text[i] <= "я":
#             text[i] += chr(ord("а") + (ord(text[i]) - ord("a") + shift) % 33)
#         elif "А" <= text[i] <= "Я":
#             text[i] += chr(ord("а") + (ord(text[i]) - ord("a") + shift) % 33)
# print(result)

#=======================================================================
# LESSON 6
#=======================================================================

# 3)
# n, m = map(int, input().split())
#
# matrix = []
# for i in range(n):
#     row = list(map(int, input().split()))
#     matrix.append(row)
#
# sum_el = 0
# # for i in range(n):
# #     for j in range(m):
# #         sum_el += matrix[i][j]
#
# for i in matrix:
#     sum_el += sum(i)
#
# print(sum_el)

# 2)
# n = int(input())
# matrix = []
#
# for i in range(n):
#     row = list(map(int, input().split()))
#     matrix.append(row)
#
# for i in range(n):
#     for j in range(i + 1, n):
#         matrix[i][j] = 0
#
# for row in matrix:
#     print(*row)

# add)
# n = int(input())
# matrix = []
#
# for i in range(n):
#     row = list(map(int, input().split()))
#     matrix.append(row)
#
# for i in range(n):
#     for j in range(i + 1, n):
#         matrix[i][n - j - 1] = 0
#
# for row in matrix:
#     print(*row)

#=======================================================================
# LESSON 7
#=======================================================================

# 1)
# n, m = map(int, input().split())
# matrix = []
#
# for i in range(n):
#     row = list(map(int, input().split()))
#     matrix.append(row)
#
# max_el = matrix[0][0]
# for i in range(n):
#     for j in range(m):
#         if matrix[i][j] > max_el:
#             max_el = matrix[i][j]
#
# for j in range(m):
#     flag = False
#     for i in range(n):
#         if matrix[i][j] == max_el:
#             flag = True
#             break
#
#     if flag:
#         for i in range (n):
#             print(matrix[i][j], end=" ")
#         print()

# 2)
# n = int(input())
# matrix = []
#
# for i in range(n):
#     row = []
#     for j in range(n):
#         row.append(abs(i - j))
#     matrix.append(row)
#
# for el in matrix:
#     print(*el)

# 3)
# n = int(input("Введите размер парраболы: "))
# square = []
#
# for i in range(n):
#     row = list(map(int, input().split()))
#     square.append(row)
#
# for i in range(n):
#     for j in range(n):
#         square[j][i], square[i][j] = square[i][j], square[j][i]
#
# for element in square:
#     print(*element)

#=======================================================================
# LESSON 8
#=======================================================================

# 1)
n = int(input("Введите количество строк: "))

matrix = []

for i in range(n):

    row = list(map(int, input().split()))
    matrix.append(row)

target = sum(matrix[0])
good = True

seen = set()

for i in range(n):

    for j in range(n):

        seen.add(matrix[i][j])

if seen != set(range(1, n * n + 1)):

    good = False

for i in range(n):

    row_sum = 0

    for j in range(n):

        row_sum += matrix[i][j]

    if row_sum != target:

        good = False

for j in range(n):

    col_sum = 0

    for i in range(n):

        col_sum += matrix[i][j]

    if col_sum != target:

        good = False

sum_d1 = 0
sum_d2 = 0

for i in range(n):

    sum_d1 += matrix[i][i]
    sum_d2 += matrix[i][n - i - 1]

if sum_d1 != target or sum_d2 != target:

    good = False

if  good:

    print("YES")

else:

    print("NO")
















