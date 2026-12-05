sent = list(map(str, input("Ввведите предложение или слово: ")))

cleansent = []
result = False

for i in sent:
    if (i != "-") and (i != "+") and (i != "(") and (i != ")") and (i != " "):
        cleansent.append(i.lower())
# print(*cleansent)

cleansent = "".join(cleansent)

if cleansent == cleansent[::-1]:
    result = True
else:
    result = False

print("Результат: ", result)