# text = input("Введите строку: ")

# slowar = {}
# for x in text:
#     k = x
#     if k in slowar:
#       slowar[k] += 1
#     else:
#        slowar[k] = 1

# print(slowar)

 #вариант 2
text = input("Введите строку: ")

slowar = {}
for char in text:
    slowar[char] = slowar.get(char,0) + 1

print(slowar)