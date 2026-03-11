import sys

def main():
    input_str = input("Введите числа через пробел: ")
    numbers = input_str.split()
    power = int(input("Введите степень: "))
    result = []
    for item in numbers:
        try:
            num = int(item)
            result.append(str(num ** power))
        except ValueError:
            result.append(item * power)

    print("Вывод:", " ".join(result))

if __name__ == "__main__":
    main()