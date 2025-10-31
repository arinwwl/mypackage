import random


def solve_task1():
    """Задача 1: Квадраты нечетных чисел"""
    filename = "task1_numbers.txt"

    # Генерация случайных чисел
    numbers = [random.randint(1, 100) for _ in range(20)]

    # Запись в файл
    with open(filename, 'w') as f:
        for num in numbers:
            f.write(f"{num}\n")

    # Поиск квадратов нечетных чисел
    count = 0
    squares_found = []

    for num in numbers:
        if num % 2 == 1:  # нечетное число
            root = num ** 0.5
            if root.is_integer():
                count += 1
                squares_found.append((num, int(root)))

    print("=== ЗАДАЧА 1 ===")
    print(f"Сгенерированные числа: {numbers}")
    print(f"Количество квадратов нечетных чисел: {count}")
    if squares_found:
        print("Найденные квадраты:")
        for num, root in squares_found:
            print(f"  {num} = {root}²")

    return count, squares_found