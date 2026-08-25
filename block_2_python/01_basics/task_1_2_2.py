string = input("Введите строку:")

clean_str = ""
for x in string.lower():
    if x.isalpha():
     clean_str += x

print((clean_str == clean_str[::-1]))
