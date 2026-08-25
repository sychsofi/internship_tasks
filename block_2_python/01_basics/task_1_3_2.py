list_str = input("Введите список строк: ").split()

start = "START"
end = "END"
result = []

if len(list_str)== 1:
 
 list_str[0] = "SINGLE" 
 result = list_str 

else:
 
 list_str[0] = start
 list_str[-1] = end
result = list_str

print(f"Результат:{result}")