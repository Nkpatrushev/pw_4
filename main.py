"""Практическая работа №4: Работа с командной строкой (GitFlow).

Вариант 7: Консольное приложение для работы с двумерными массивами.
"""

import random


def print_main_menu():
    """Вывод главного меню программы."""
    print("\nГлавное меню:")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Выполнение функций")
    print("5. Выход")


def input_size():
    """Ввод размеров матрицы (строки и столбцы)."""
    print("\nВведите размер массива")
    try:
        r = int(input("Количество строк: "))
        c = int(input("Количество столбцов: "))
        if r <= 0 or c <= 0:
            print("Ошибка: размеры должны быть положительными числами.")
            return 0, 0
        print(
            f"Размер установлен: "
            f"{r} строк, {c} столбцов."
        )
        return r, c
    except ValueError:
        print("Ошибка: введите корректные целые числа.")
        return 0, 0


def read_element(i, j):
    """Запрашивает одно число, пока пользователь не введёт его правильно."""
    while True:
        try:
            return int(input(f"Элемент [{i}][{j}]: "))
        except ValueError:
            print("Введите целое число.")


def create_array(rows, cols):
    """Создание массива вручную или автоматически."""
    if rows <= 0 or cols <= 0:
        print("\nСначала задайте размер массива (пункт 1)!")
        return None

    while True:
        print("\nСоздание массива:")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Ваш выбор: ").strip()

        if choice == "1":
            new_matrix = []
            print(f"Введите элементы матрицы ({rows}x{cols}):")
            for i in range(rows):
                row = []
                for j in range(cols):
                    row.append(read_element(i, j))
                new_matrix.append(row)
            print("Массив создан")
            return new_matrix
        elif choice == "2":
            new_matrix = [
                [random.randint(0, 100) for _ in range(cols)]
                for _ in range(rows)
            ]
            print(
                "Массив создан (заполнен случайными числами от 0 до 100)"
            )
            return new_matrix
        elif choice == "3":
            return None
        else:
            print("Некорректный выбор. Попробуйте снова.")


def show_matrix(matrix):
    """Вывод текущего двумерного массива на экран."""
    if matrix is None:
        print("\nМассив еще не создан!")
        return
    print("\nВаш массив:")
    for row in matrix:
        print(row)


def func_3_negative_indices(matrix):
    """Функция 3: Печать индексов отрицательных элементов."""
    print("\nФункция 3: Индексы отрицательных элементов")
    found = False
    for i, row in enumerate(matrix):
        for j, val in enumerate(row):
            if val < 0:
                print(
                    f"Отрицательный элемент {val} "
                    f"находится в строке {i}, столбце {j}"
                )
                found = True
    if not found:
        print("В массиве нет отрицательных элементов.")


def func_5_multiples_of_5(matrix):
    """Функция 5: Вывод элементов, кратных 5, и их индексов."""
    print("\nФункция 5: Элементы, кратные 5, и их индексы")
    found = False
    for i, row in enumerate(matrix):
        for j, val in enumerate(row):
            if val % 5 == 0:
                print(
                    f"Элемент {val} кратен 5: "
                    f"строка {i}, столбец {j}"
                )
                found = True
    if not found:
        print("Элементов, кратных 5, не найдено.")


def func_6_sums_rows_cols(matrix):
    """Функция 6: Вычисление суммы элементов каждой строки и столбца."""
    print("\nФункция 6: Суммы строк и столбцов")
    print("Суммы строк:")
    for i, row in enumerate(matrix):
        print(f"Строка {i}: {sum(row)}")

    print("Суммы столбцов:")
    for j in range(len(matrix[0])):
        col_sum = sum(row[j] for row in matrix)
        print(f"Столбец {j}: {col_sum}")


def func_22_even_sum(matrix):
    """Функция 22: Нахождение суммы всех четных элементов массива."""
    print("\nФункция 22: Сумма четных элементов массива")
    even_sum = 0
    even_count = 0
    for row in matrix:
        for val in row:
            if val % 2 == 0:
                even_sum += val
                even_count += 1
    print(f"Количество четных элементов: {even_count}")
    print(f"Сумма четных элементов: {even_sum}")


def func_15_subtract_last_row(matrix):
    """Функция 15: Вычитание последней строки из всех, кроме последней."""
    if len(matrix) < 2:
        print("\nДля выполнения функции требуется как минимум 2 строки!")
        return
    print(
        "\nФункция 15: Поэлементное вычитание "
        "последней строки из всех строк, кроме последней"
    )
    last_row = matrix[-1]
    print(f"Последняя строка (вычитаемое): {last_row}")
    for i in range(len(matrix) - 1):
        for j in range(len(matrix[0])):
            matrix[i][j] -= last_row[j]
    print("Результат операции (обновленный массив):")
    for row in matrix:
        print(row)


def execute_functions(matrix):
    """Подменю выполнения вычислительных функций."""
    if matrix is None:
        print("\nМассив еще не создан! Сначала создайте массив.")
        return

    while True:
        print("\nВыполнение функций")
        print("1. Функция 3: Индексы отрицательных элементов")
        print("2. Функция 5: Элементы, кратные 5")
        print("3. Функция 6: Суммы строк и столбцов")
        print("4. Функция 22: Сумма четных элементов")
        print("5. Функция 15: Вычитание последней строки")
        print("6. Сумма всех элементов")
        print("0. Назад")
        choice = input("Выберите функцию: ").strip()

        if choice == "1":
            func_3_negative_indices(matrix)
        elif choice == "2":
            func_5_multiples_of_5(matrix)
        elif choice == "3":
            func_6_sums_rows_cols(matrix)
        elif choice == "4":
            func_22_even_sum(matrix)
        elif choice == "5":
            func_15_subtract_last_row(matrix)
        elif choice == "6":
            total = 0
            for row in matrix:
                total += sum(row)
            print("Сумма всех элементов:", total)
        elif choice == "0":
            break
        else:
            print("Некорректный выбор. Попробуйте снова.")


def main():
    """Точка входа в программу."""
    rows = 0
    cols = 0
    matrix = None

    while True:
        print_main_menu()
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            r, c = input_size()
            if r > 0 and c > 0:
                rows, cols = r, c
                matrix = None
        elif choice == "2":
            new_mat = create_array(rows, cols)
            if new_mat is not None:
                matrix = new_mat
        elif choice == "3":
            show_matrix(matrix)
        elif choice == "4":
            execute_functions(matrix)
        elif choice == "5":
            print("\nВыход из программы.")
            break
        else:
            print("\nНекорректный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()
