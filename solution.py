"""Упражнения 1.5–1.7. Ключ --input включает ручной ввод."""
import sys
import keyword

def greeting(a):
    return 'Hello ' + a

def product(n, m, word):
    return str(n * m) + word

def power(n, m):
    if type(n) is not int or type(m) is not int:
        raise TypeError("Ожидается пара целых чисел")
    if n == 0 and m < 0:
        raise ZeroDivisionError("Ноль в отрицательной степени")
    result = 1
    for _ in range(abs(m)):
        result *= n
    return result if m >= 0 else 1 / result

if __name__ == "__main__":
    if '--input' in sys.argv:
        a = input("Имя: ")
        print('Hello ' + a)
        n, m = int(input()), int(input())
        word = str(input("Название предмета с пробелом: "))
        print(str(n * m) + word)
        a = int(5)
        b = str(input())
        print(str(a) + b)
        n, m = int(input("Основание: ")), int(input("Показатель: "))
        print(power(n, m), n ** m)
    else:
        print(greeting("Алексей"), product(2, 3, " яблоки"), power(2, 5), sep="\n")
        print([x for x in ("int","str","print","input") if keyword.iskeyword(x)])
