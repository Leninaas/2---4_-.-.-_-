
total = 0

number = int(input("Введите число (для завершения введите -1): "))

while number != -1:
    
    total = total + number  
    
    number = int(input("Введите следующее число (для завершения введите -1): "))

print(f"Сумма введенных чисел (без учета -1): {total}")
