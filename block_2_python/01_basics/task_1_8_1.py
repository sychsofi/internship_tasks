import random as rd
import string as str

try:
    parol = int(input("введите длину пароля: "))
except ValueError:
    print("ошибка! введите число!")
    exit()

if parol <= 0:
    print("длина пароля должна быть больше 0!")
    exit()

tipe = input("введите тип символов(буквы, буквы + цифры, буквы + цифры + спецсимволы): ")


if tipe == "буквы":
 chars = str.ascii_letters
elif tipe == "буквы + цифры":
 chars = str.ascii_letters + str.digits 
elif tipe == "буквы + цифры + спецсимволы":
 chars = str.ascii_letters + str.digits + str.punctuation
else:
  print("нет такого ответа!")
  exit()

password = ""
for _ in range(parol):
 password += rd.choice(chars)

print(f"сгенерированный пароль: {password}")
