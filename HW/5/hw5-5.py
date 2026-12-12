sent = list(map(str, input("Введите предложение: ")))
# print(sent)

result = []
result.append(len(sent))

words = 0
sentences = 0

if sent[-1] != "." and sent[-1] != "!" and sent[-1] != "?":
    sentences += 1

sent = "".join(sent)
sent = sent.split()
# print(sent)

for i in sent:
    words += 1
    if i[-1] == "." or i[-1] == "!" or i[-1] == "?": # if i in ".!?":
        sentences += 1

result.append(words)
result.append(sentences)

# print(*result)
print(f"Символов: {result[0]}\nСлов: {result[1]}\nПредложений: {result[2]}")

