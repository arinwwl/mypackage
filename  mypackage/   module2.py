import random
import struct


def solve_task2():
    """Задача 2: Максимальный модуль нечетных позиций"""
    filename = "task2_numbers.dat"
    n = 15

    # Генерация случайных действительных чисел
    numbers = [random.uniform(-50, 50) for _ in range(n)]

    # Запись в бинарный файл
    with open(filename, 'wb') as f:
        for num in numbers:
            f.write(struct.pack('d', num))

    # Поиск максимального модуля на нечетных позициях
    max_abs_value = 0
    max_position = 0
    max_number = 0

    for i, num in enumerate(numbers, 1):  # нумерация с 1
        if i % 2 == 1:  # нечетная позиция
            abs_val = abs(num)
            if abs_val > max_abs_value:
                max_abs_value = abs_val
                max_position = i
                max_number = num

    print("=== ЗАДАЧА 2 ===")
    print(f"Сгенерированные числа: {[f'{x:.2f}' for x in numbers]}")
    print(f"Наибольший модуль на нечетных позициях: {max_abs_value:.2f}")
    print(f"Число: {max_number:.2f} на позиции {max_position}")

    return max_abs_value, max_number, max_position