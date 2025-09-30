"""Модуль для решения заданий из файла README.md."""


class Exercise123:
    """Класс для решения первого и второго заданий."""

    def __init__(self):
        self.list_1 = []
        self.list_2 = []

    def enter_lists_elements(self):
        """Функция для ввода элементов списков.

        Атрибуты:
        list_1 - список для проверки
        list_2 - список с нужными элементами
        """
        self.list_1 = input("\nВведите элементы первого списка через пробел:\n").split()
        self.list_2 = input("\nВведите элементы второго списка через пробел:\n").split()
        return self.list_1, self.list_2

    def check_list(self):
        """Функция проверяющая вхождение одного списка в другой."""
        # Сделаем копию второго списка
        list2_copy = self.list_2.copy()

        # Проверяем входит ли первый список во второй
        for element in self.list_1:
            if element in list2_copy:
                list2_copy.remove(element)
            else:
                return False
        return True

    def exchange_lists_elements(self):
        """Функция для обмена листов элементами."""
        print("До обмена:")
        print("list_1 = ", self.list_1)
        print("list_2 = ", self.list_2)

        for i in range(len(self.list_1)):
            temp = self.list_1[i]
            self.list_1[i] = self.list_2[i]
            self.list_2[i] = temp

        print("\nПосле обмена:")
        print("list1 = ", self.list_1)
        print("list2 = ", self.list_2)

    def exit_yes_no(self, exercise_number):
        while True:
            yes_no = input(f"\nВведите 'ДА', если хотите повторить задание №{
            exercise_number} или введите 'НЕТ', если хотите закончить:\n")
            if yes_no.lower() == "да":
                break
            elif yes_no.lower() == "нет":
                exit()

    def main_exercise_1(self):
        """Вызов методов выполняющих первое задание."""
        self.enter_lists_elements()
        result = self.check_list()
        print(f"\nПервый список {"входит" if result else "не входит"} во второй.")

    def main_exercise_2(self):
        """Вызов методов выполняющих второе задание."""
        self.enter_lists_elements()
        self.exchange_lists_elements()

    def enter_matrix_elements(self, matirix_name):
        """Функция в которой задаем количество строк, столбцов и сами
        элементы матрицы.

        Атрибуты:
        row - список для первой строки
        matrix - список для всех элементов матрицы
        """
        while True:
            try:
                # n — количество строк
                n = int(input(f"Введите количество строк матрицы {matirix_name}: "))
                break
            except ValueError:
                print("Введено не число!\n")

        while True:
            try:
                # m — количество столбцов
                m = int(input(f"Введите количество столбцов матрицы {matirix_name}: "))
                break
            except ValueError:
                print("Введено не число!\n")

        matrix = []
        print(f"Задайте элементы матрицы {matirix_name} {n}x{m} :\n")
        for i in range(n):
            while True:
                try:
                    enter_row_elements = input(f"Задайте {i + 1} строку матрицы:\n")
                    break
                except ValueError:
                    print("Введено не число!\n")
            row = []
            for element in enter_row_elements.split():
                row.append(int(element))
            matrix.append(row)
        return matrix, n, m

    def multiple_matrix(self):
        """Функция для перемножения матриц.

        Атрибуты:
        matrix_A - заданная матрица
        matrix_B - заданная матрица
        """
        print("В данном задании предоставлена возможность перемножение матриц с размерностью не больше чем 3х3.\n")

        # Задаем матрицу А
        matrix_A, n_A, m_A = self.enter_matrix_elements("A")

        # Задаем матрицу Б
        matrix_B, n_B, m_B = self.enter_matrix_elements("Б")

        if m_A == n_B:

            # Создаем результирующую матрицу, заполненную нулями
            matrix_C = [[0 for _ in range(m_B)] for _ in range(n_A)]

            for i in range(n_A):
                for j in range(m_B):
                    for k in range(m_A):
                        matrix_C[i][j] += matrix_A[i][k] * matrix_B[k][j]

            return matrix_C
        else:
            print("Матрицы можно перемножать, если число столбцов первой матрицы равно числу строк второй матрицы!!!")
            return None

    def main_exercise_3(self):
        """Вызов методов выполняющих третье задание.

        Атрибуты:
        matrix_result - матрица, получившаяся после перемножения двух матриц
        """
        # Выводим на экран матрицу, получившуюся после перемножения двух матриц
        matrix_result = self.multiple_matrix()

        if matrix_result is not None:
            print("\nРезультат умножения матриц:")
            for row in matrix_result:
                print(row)
        else:
            print("Умножение не выполнено из-за ошибки размерности.")


while True:
    print("Введите номер задания, которое хотите проверить: ")
    exercise_number = input("№")
    match exercise_number:
        case "1":
            print("Вы выбрали задание №1:")
            while True:
                exercise_1 = Exercise123()
                exercise_1.main_exercise_1()
                exercise_1.exit_yes_no(exercise_number)
        case "2":
            print("Вы выбрали задание №2:")
            while True:
                exercise_2 = Exercise123()
                exercise_2.main_exercise_2()
                exercise_2.exit_yes_no(exercise_number)
        case "3":
            print("Вы выбрали задание №3:")
            while True:
                exercise_3 = Exercise123()
                exercise_3.main_exercise_3()
                exercise_3.exit_yes_no(exercise_number)
        case _:
            print("Такого задания нет!")