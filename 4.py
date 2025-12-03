#Задание 4. Индексация
#Попроси пользователя ввести строку.
#Выведи первый и последний символ строки, а также символ посередине.

text = input("Введите строку: ")
length = len(text)

if length > 0:
    first_char = text[0]
    print(f"Первый символ: {first_char}")

    last_char = text[-1]
    print(f"Последний символ: {last_char}")

    if length % 2 == 1:
        middle_index = length // 2
        middle_char = text[middle_index]
        print(f"Символ посередине: {middle_char}")
    else:
        left_middle_index = length // 2 - 1
        right_middle_index = length // 2
        print(f"Два средних символа: {text[left_middle_index]}{text[right_middle_index]}")
else:
    print("Вы ввели пустую строку")

