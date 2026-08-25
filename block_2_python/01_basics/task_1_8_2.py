
bank = 0
while True:
 
 vvod = input("введите слово из меню(пополнить,снять,баланс,выход): ")

 if vvod == "пополнить":
    summ = int(input("введите сумму: "))
    bank += summ
    print(f"теперь баланс составляет: {bank}")

 elif vvod == "снять":
   diff = int(input("введите сумму: "))
   if diff > bank:
    print("на счёте недостаточно средств")
   else:   
    bank -= diff
    print(f"теперь баланс составляет: {bank}")

 elif vvod == "баланс":
   print(f"ваш баланс составляет: {bank}")

 elif vvod == "выход":
   exit()
 else:
   print("неправильный ввод!")