#Задание 10. Обработка чисел в строке
#Попроси пользователя ввести строку, содержащую числа, например "123 456 789".
#Раздели строку на числа и выведи их сумму.


text = input("Введите строку с числами, разделенными пробелами: ")
parts = text.split()

total_sum = 0
numbers = []

for part in parts:
    try:
        number = float(part)
        numbers.append(number)
        total_sum += number
    except ValueError:
        print(f"Элемент '{part}' не является числом и будет пропущен")

print(f"Найденные числа: {numbers}")
print(f"Сумма чисел: {total_sum}")