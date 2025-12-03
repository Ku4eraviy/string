#Задание 5. Срезы
#Попроси ввести строку.
#Выведи:

#первые 3 символа,
#последние 3 символа,
#строку без первого и последнего символа.

text = input("Введите строку: ")
length = len(text)

if length >= 3:
    first_three = text[:3]
    print(f"Первые 3 символа: {first_three}")

    last_three = text[-3:]
    print(f"Последние 3 символа: {last_three}")

    without_edges = text[1:-1]
    print(f"Без первого и последнего: {without_edges}")
    
else:
    print("Строка слишком короткая. Нужно минимум 3 символа.")