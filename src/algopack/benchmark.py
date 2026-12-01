"""Запуск: python -m algopack.benchmark  ->  выводит Markdown-таблицу (медиана, мс)."""
import statistics
import time
from typing import Callable, Dict, List

from .generators import GENERATORS
from .sorting import insertion_sort, merge_sort

SIZES = (100, 1000, 10000)
REPEATS = 5
SORTS: Dict[str, Callable[[List[int]], List[int]]] = {
    "insertion": insertion_sort,
    "merge": merge_sort,
}


def bench(func: Callable[[List[int]], List[int]], data: List[int],
          repeats: int = REPEATS) -> float:
    """Медианное время func(data) в миллисекундах по repeats запускам."""
    times: List[float] = []
    for _ in range(repeats):
        copy = list(data)  # независимая копия, создаётся вне замера
        t0 = time.perf_counter()
        func(copy)
        times.append(time.perf_counter() - t0)
    return statistics.median(times) * 1000


def main(seed: int = 42) -> None:
    """Печатает Markdown-таблицу для всех сортировок, наборов и размеров."""
    print("| sort | input | n | median, ms |")
    print("|---|---|---|---|")
    for sname, sfunc in SORTS.items():
        for gname, gen in GENERATORS.items():
            for n in SIZES:
                data = gen(n, seed)  # генерация вне замера
                print(f"| {sname} | {gname} | {n} | {bench(sfunc, data):.3f} |")


if __name__ == "__main__":
    main()
