list_str = input("Введите список строк: ").split()

slowar = {}
for x in list_str:
    k = x[0]
    if k in slowar:
     slowar[k].append(x)
    else:
       slowar[k] = [x]

print(slowar)