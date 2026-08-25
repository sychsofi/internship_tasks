import numpy as np

number1 = int(input("Введите размер массива N: "))
number2 = int(input("Введите размер массива M: "))

b = np.random.randint(1,100, size = (number1,number2))
summ = b.sum(axis = 1)

print(b)
print(summ)
