number = list(map(str, input("Ввведите номер телефона: ")))
cleannumber = []

for i in number:
    if (i != "-") and (i != "+") and (i != "(") and (i != ")") and (i != " "): # вместо этого i.isdigit()
        cleannumber.append(i)
# print(*cleannumber)

cleannumber = "".join(cleannumber)
# print(cleannumber)
# print(len(cleannumber))

if len(cleannumber) == 11:

    if cleannumber[0] == "7" or cleannumber[0] == "8":
        print("+" + cleannumber[0], "(" + cleannumber[1] + cleannumber[2] + cleannumber[3] + ")", cleannumber[4] + cleannumber[5] + cleannumber[6] + "-" + cleannumber[7] + cleannumber[8] + "-" + cleannumber[9] + cleannumber[10])
        # print(f"+7 ({cleannumber[1:4]}) {cleannumber[4:7]}-{cleannumber[7:9]}-{cleannumber[9:11]}")
    else:
        print(cleannumber)

else:
    print("Ошибка: неверное количество цифр")