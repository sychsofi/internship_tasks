numbers = input("Введите числа:").split()
numbers = [int(x) for x in numbers]

clean_list = []

for x in numbers:
    if x >= 0:
        clean_list.append(x)

sort_numb = sorted(clean_list)

print(f"Результат:{sort_numb}")