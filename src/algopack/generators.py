"""Генераторы тестовых наборов. Один и тот же seed даёт один и тот же результат."""
import random
from typing import Callable, Dict, List, Optional


def random_list(n: int, seed: Optional[int] = None) -> List[int]:
    """Случайный список из n целых чисел от -n до n."""
    rng = random.Random(seed)
    return [rng.randint(-n, n) for _ in range(n)]


def sorted_list(n: int, seed: Optional[int] = None) -> List[int]:
    """Отсортированный по возрастанию список."""
    return sorted(random_list(n, seed))


def reversed_list(n: int, seed: Optional[int] = None) -> List[int]:
    """Отсортированный по убыванию список."""
    return sorted(random_list(n, seed), reverse=True)


def nearly_sorted(n: int, seed: Optional[int] = None) -> List[int]:
    """Отсортированный список, в котором переставлено ~1% пар."""
    rng = random.Random(seed)
    a = sorted_list(n, seed)
    for _ in range(max(1, n // 100)):
        i, j = rng.randrange(n), rng.randrange(n)
        a[i], a[j] = a[j], a[i]
    return a


def many_duplicates(n: int, seed: Optional[int] = None) -> List[int]:
    """Список, где всего 10 разных значений (0..9)."""
    rng = random.Random(seed)
    return [rng.randint(0, 9) for _ in range(n)]


GENERATORS: Dict[str, Callable[[int, Optional[int]], List[int]]] = {
    "random": random_list,
    "sorted": sorted_list,
    "reversed": reversed_list,
    "nearly_sorted": nearly_sorted,
    "duplicates": many_duplicates,
}
