sent = list(map(str, input("Ввведите предложение или слово: ")))

cleansent = []
for i in sent:
    if (i != "-") and (i != "+") and (i != "(") and (i != ")") and (i != " "): # i.isalpha()
        cleansent.append(i.lower())
# print(*cleansent)

cleansent = "".join(cleansent)
result = (cleansent == cleansent[::-1])

print("Результат: ", result)