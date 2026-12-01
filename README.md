# algopack

Алгоритмический мини-пакет: НОД (итеративно и рекурсивно), insertion sort, merge sort, стек, генераторы наборов, benchmark.

## Установка и запуск

```
pip install -e .
pytest
python -m algopack.benchmark
```

## Что реализовано

- `gcd_iter`, `gcd_rec` — НОД (алгоритм Евклида). `TypeError` для не-`int`, `ValueError` для отрицательных чисел.
- `insertion_sort`, `merge_sort` — возвращают новый список, вход не меняют. Принимают `list`/`tuple`, иначе `TypeError`; несравнимые элементы тоже дают `TypeError`. Поддерживают пустой список, дубликаты, отрицательные числа, параметр `key` (бонус) и стабильны (бонус, проверено тестом).
- `Stack` — `push`, `pop`, `peek`, `len`, `bool`. `pop`/`peek` на пустом стеке вызывают `EmptyStackError`.
- `generators` — `random`, `sorted`, `reversed`, `nearly_sorted`, `duplicates`; параметр `seed` даёт воспроизводимый результат.

## Ограничение рекурсии Python

По умолчанию лимит глубины рекурсии равен 1000 (`sys.getrecursionlimit()`). При превышении возникает `RecursionError`. Для `gcd_rec` это не проблема: глубина растёт как $O(\log b)$. Для `merge_sort` глубина равна $\log_2 n$.
