total = 0

while True: 
    number = int(input("Введите число (для завершения введите -1): "))
    
    if number == -1:
        break
    
    total += number

print(f"Сумма введенных чисел: {total}")
