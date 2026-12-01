"""Сортировки. Обе функции возвращают НОВЫЙ список, вход не меняют.

Принимают list или tuple; иначе TypeError. Если элементы несравнимы
между собой, Python сам поднимает TypeError.
"""
from typing import Any, Callable, List, Optional, Sequence, TypeVar

T = TypeVar("T")
Key = Optional[Callable[[T], Any]]


def _check(data: Sequence[T]) -> None:
    """Проверяет, что вход - list или tuple."""
    if not isinstance(data, (list, tuple)):
        raise TypeError("ожидается list или tuple")


def insertion_sort(data: Sequence[T], key: Key = None) -> List[T]:
    """Сортировка вставками, O(n^2), стабильная. Возвращает новый список."""
    _check(data)
    k: Callable[[T], Any] = key or (lambda x: x)
    res = list(data)
    for i in range(1, len(res)):
        cur = res[i]
        j = i - 1
        while j >= 0 and k(res[j]) > k(cur):
            res[j + 1] = res[j]
            j -= 1
        res[j + 1] = cur
    return res


def merge_sort(data: Sequence[T], key: Key = None) -> List[T]:
    """Сортировка слиянием, O(n log n), стабильная. Возвращает новый список."""
    _check(data)
    k: Callable[[T], Any] = key or (lambda x: x)
    return _msort(list(data), k)


def _msort(a: List[T], key: Callable[[T], Any]) -> List[T]:
    """Рекурсивная часть merge sort."""
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = _msort(a[:mid], key), _msort(a[mid:], key)
    res: List[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):  # <= даёт стабильность
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res
