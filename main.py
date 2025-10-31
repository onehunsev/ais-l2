import numpy as np
import matplotlib.pyplot as plt


class TriangularFuzzySet:

    def __init__(self, name, a, b, c):
        """
        Инициализация треугольного нечеткого множества
        a, b, c - параметры треугольной функции (a ≤ b ≤ c)
        """
        self.name = name
        self.a = a
        self.b = b
        self.c = c

    def membership(self, x):
        #Вычисление степени принадлежности элемента x
        if x <= self.a:
            return 0.0
        elif self.a < x <= self.b:
            return (x - self.a) / (self.b - self.a)
        elif self.b < x < self.c:
            return (self.c - x) / (self.c - self.b)
        else:
            return 0.0

    def plot(self, x_range, color='blue', label=None):
        #Визуализация функции принадлежности
        y = [self.membership(x) for x in x_range]
        plt.plot(x_range, y, color=color, label=label or self.name)
        plt.fill_between(x_range, y, alpha=0.2, color=color)


def intersection_of_fuzzy_sets(sets, objects):
    """
    Выполняет операцию пересечения нечетких множеств

    Parameters:
    sets - список нечетких множеств
    objects - список четких объектов для оценки

    Returns:
    result - словарь с результатами пересечения для каждого объекта
    """
    result = {}

    for obj in objects:
        # Пересечение = минимум из степеней принадлежности
        membership_values = [f_set.membership(obj) for f_set in sets]
        intersection_value = min(membership_values)

        result[obj] = {
            'membership_values': membership_values,
            'intersection': intersection_value
        }

    return result


def main():
    print("=== Операция пересечения нечетких множеств ===")
    print("С треугольными функциями принадлежности\n")

    # Ввод параметров первого нечеткого множества
    print("Введите параметры первого треугольного нечеткого множества (a, b, c):")
    a1 = float(input("a (левая граница): "))
    b1 = float(input("b (вершина): "))
    c1 = float(input("c (правая граница): "))

    # Ввод параметров второго нечеткого множества
    print("\nВведите параметры второго треугольного нечеткого множества (a, b, c):")
    a2 = float(input("a (левая граница): "))
    b2 = float(input("b (вершина): "))
    c2 = float(input("c (правая граница): "))

    # Создание нечетких множеств
    set1 = TriangularFuzzySet("Множество 1", a1, b1, c1)
    set2 = TriangularFuzzySet("Множество 2", a2, b2, c2)

    # Определение универсума для анализа
    universe_start = min(a1, a2) - 1
    universe_end = max(c1, c2) + 1
    universe = np.linspace(universe_start, universe_end, 1000)

    # Ввод четких объектов для анализа
    print("\nВведите четкие объекты для анализа (через пробел):")
    objects_input = input().split()
    objects = [float(obj) for obj in objects_input]

    # Выполнение операции пересечения
    sets_list = [set1, set2]
    intersection_result = intersection_of_fuzzy_sets(sets_list, objects)

    print("\n" + "=" * 50)
    print("РЕЗУЛЬТАТЫ ПЕРЕСЕЧЕНИЯ:")
    print("=" * 50)

    for obj, data in intersection_result.items():
        print(f"\nОбъект: {obj}")
        print(f"  Принадлежность множеству 1: {data['membership_values'][0]:.3f}")
        print(f"  Принадлежность множеству 2: {data['membership_values'][1]:.3f}")
        print(f"  Пересечение (min): {data['intersection']:.3f}")

    # Визуализация
    plt.figure(figsize=(12, 6))

    # Функции принадлежности исходных множеств
    set1.plot(universe, color='blue', label='Множество 1')
    set2.plot(universe, color='red', label='Множество 2')

    # Функция принадлежности пересечения
    intersection_y = [min(set1.membership(x), set2.membership(x)) for x in universe]
    plt.plot(universe, intersection_y, color='green', linewidth=2,
             label='Пересечение (min)')
    plt.fill_between(universe, intersection_y, alpha=0.2, color='green')

    # Отметки для анализируемых объектов
    for obj in objects:
        intersection_val = min(set1.membership(obj), set2.membership(obj))
        plt.plot([obj, obj], [0, intersection_val], 'k--', alpha=0.7)
        plt.plot(obj, intersection_val, 'ko', markersize=6)
        plt.annotate(f'{obj}', (obj, -0.05), ha='center', va='top')

    plt.title('Операция пересечения нечетких множеств')
    plt.xlabel('Универсум')
    plt.ylabel('Степень принадлежности')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.ylim(-0.1, 1.1)
    plt.show()

    # Дополнительный анализ
    print("\n" + "=" * 50)
    print("ДОПОЛНИТЕЛЬНЫЙ АНАЛИЗ:")
    print("=" * 50)

    # Находим максимальное значение пересечения (уровень сходства множеств)
    max_intersection = max([min(set1.membership(x), set2.membership(x)) for x in universe])
    print(f"Максимальное значение пересечения: {max_intersection:.3f}")

    # Ядро пересечения (элементы с принадлежностью 1)
    core_elements = [x for x in universe if min(set1.membership(x), set2.membership(x)) == 1.0]
    if core_elements:
        print(f"Ядро пересечения: от {min(core_elements):.2f} до {max(core_elements):.2f}")
    else:
        print("Ядро пересечения: пустое")


if __name__ == "__main__":
    main()