FULL_NAME = "Люлько Станіслав Сергійович"


def progression_sum(n):
    if n < 0:
        raise ValueError("Кількість членів не може бути від’ємною")
    return n * (n + 1)


def main():
    print(FULL_NAME)

    try:
        n = int(input("Введіть кількість членів прогресії n: "))
        result = progression_sum(n)
        print(f"Сума перших {n} членів: {result}")
    except ValueError:
        print("Помилка: введіть ціле число, не менше нуля.")


if __name__ == "__main__":
    main()