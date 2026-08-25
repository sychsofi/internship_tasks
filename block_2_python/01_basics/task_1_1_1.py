numbers = input("Введите числа через пробел: ").split()
numbers = [float(x) for x in numbers]

min_num = min(numbers)
max_num = max(numbers)
diff = max_num - min_num

print(f"Минимальное: {min_num}")
print(f"Максимальное: {max_num}")
print(f"Разница: {diff}")