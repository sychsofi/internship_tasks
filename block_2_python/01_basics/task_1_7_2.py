import pandas as pd

#для создания файла.csv

# sales_data = [
# 		{"product": "apple", "price": 2.0, "quantity": 64},
# 		{"product": "banana", "price": 2.2, "quantity": 78},
# 		{"product": "orange", "price": 1.9, "quantity": 92},
# 		{"product": "milk", "price": 2.4, "quantity": 77},
# 		{"product": "butter", "price": 2.0, "quantity": 88},
# 		{"product": "eggs", "price": 2.6, "quantity": 81},
# 		{"product": "juice", "price": 1.8, "quantity": 45},
# 		{"product": "tea", "price": 3.2, "quantity": 68},
# 		{"product": "cheese", "price": 1.0, "quantity": 34},
# 		{"product": "cake", "price": 2.0, "quantity": 23},
# 	]

# df_sales = pd.DataFrame(sales_data)

# df_sales.to_csv('1_7_2_sales_data.csv', index = False)

# print(df_sales)

#загрузка и анализ

df_sales = pd.read_csv('1_7_2_sales_data.csv')

df_sales['revenue'] = df_sales['price'] * df_sales['quantity']

total_revenue = df_sales['revenue'].sum()

average_chek = df_sales['revenue'].mean()

print("данные о продажах:\n")
print(df_sales)
print(f"\nобщий доход: {total_revenue}")
print(f"\nсредний чек: {average_chek}")