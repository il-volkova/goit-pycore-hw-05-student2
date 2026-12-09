from typing import Callable


def caching_fibonacci() -> Callable[[int], int]:
    """
    Створює функцію fibonacci(n) з власним кешем.

    Кеш живе у замиканні, тому між викликами fibonacci
    вже обчислені значення не рахуються повторно.
    """
    cache: dict[int, int] = {}

    def fibonacci(n: int) -> int:
        if n <= 0:
            return 0
        if n == 1:
            return 1
        # Якщо значення вже є в кеші, повертаємо його без рекурсії
        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


if __name__ == "__main__":
    fib = caching_fibonacci()
    print(fib(10))  # 55
    print(fib(15))  # 610
