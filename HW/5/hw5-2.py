sent = list(map(str, input("Введите предложение: ").split()))
# print(sent)

pastlen = 0
winner = ""

for i in sent:
    if len(i) > pastlen:
        if len(i) == len(winner):
            continue
        elif len(i) > len(winner):
            pastlen = len(i)
            winner = i
        else:
            pastlen = len(i)
    elif len(i) == pastlen:
        if pastlen == len(winner):
            continue
        elif pastlen > len(winner):
            pastlen = len(i)
            winner = i
        else:
            pastlen = len(i)
    else:
        pastlen = len(i)

print(winner)

# альтернативное решение
text = input()
words = text.split()

longest = ""
for word in words:
    if len(word) > len(longest):  # строго >, поэтому остаётся первое
        longest = word

print(longest)
        