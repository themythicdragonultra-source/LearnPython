sent = list(map(str, input("Введите предложение: ").split()))
print(sent)

result = []

for i in sent:
    if i[0] == "а" or i[0] == "е" or i[0] == "ё" or i[0] == "и" or i[0] == "о" or i[0] == "у" or i[0] == "ы" or i[0] == "э" or i[0] == "ю" or i[0] == "я":
        result.append(i[0].upper() + i[1:])
    else:
        result.append(i)

print(" ".join(result))
