# Автор: Василий Никитин
import math
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b

def sqrt(x):
    if x < 0:
        raise ValueError("Нельзя вычислить квадратный корень из отрицательного числа")
    return int(math.sqrt(x))


if __name__ == "__main__":
    print("Простой калькулятор запущен.")
    print(f"2 + 2 = {add(2, 2)}")
    print(f"5 * 3 = {multiply(5, 3)}")
    print(f"Квадратный корень из 16 = {sqrt(16)}")