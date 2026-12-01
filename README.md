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

## Сопоставление с теорией

- **Insertion sort**, $O(n^2)$: при росте $n$ в 10 раз время на `random` растёт примерно в 100 раз ($17{,}8 \to 1954$ мс при $1000 \to 10000$). На `reversed` (худший случай) время вдвое больше, чем на `random`. На `sorted` время линейное, $O(n)$ ($0{,}08 \to 0{,}88$ мс). На `nearly_sorted` оно почти линейное.
- **Merge sort**, $O(n \log n)$: рост в 10 раз по $n$ даёт рост около $10 \cdot \frac{\log 10000}{\log 1000} \approx 13$ раз ($1{,}1 \to 15{,}3$ мс). Время почти не зависит от типа входа.
