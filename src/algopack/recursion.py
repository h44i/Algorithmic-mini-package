"""НОД: итеративно и рекурсивно (алгоритм Евклида)."""


def _check(a: int, b: int) -> None:
    """Проверяет, что оба аргумента - неотрицательные int."""
    for x in (a, b):
        if isinstance(x, bool) or not isinstance(x, int):
            raise TypeError("gcd: аргументы должны быть int")
        if x < 0:
            raise ValueError("gcd: аргументы должны быть неотрицательными")


def gcd_iter(a: int, b: int) -> int:
    """НОД итеративно. TypeError - не int, ValueError - отрицательное число."""
    _check(a, b)
    while b:
        a, b = b, a % b
    return a


def gcd_rec(a: int, b: int) -> int:
    """НОД рекурсивно. TypeError - не int, ValueError - отрицательное число."""
    _check(a, b)
    return a if b == 0 else gcd_rec(b, a % b)