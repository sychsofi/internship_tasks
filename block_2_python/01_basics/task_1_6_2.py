import numpy as np

np.set_printoptions(precision=2, suppress=True)

days = np.arange(10000)

noise = np.random.normal(0,1, size = 10000)

base = 20 + 15*np.sin(days / 1000)

temp = base + noise 
temp_std = temp.std()

temp_max = temp.max()

temp_min= temp.min()

temp_mean = temp.mean()

below_mean = temp < temp_mean
current_count = 0
max_count = 0

for x in below_mean:
  if x == True:
   current_count += 1
   if current_count > max_count:
    max_count = current_count
  else:
   current_count = 0

print(temp[:7])

print(f"максимальная {temp_max:.2f}")

print(f"минимальная {temp_min:.2f}")

print(f"среднее {temp_mean:.2f}")

print(f"среднее отклонение {temp_std:.2f}")

print(f"число дней,когда температура была ниже среднего {max_count}")