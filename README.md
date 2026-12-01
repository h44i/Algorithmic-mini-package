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

## Benchmark

5 повторов, медиана в мс, seed = 42. Генерация входа и копирование не входят в замер.

| sort | input | n | median, ms |
|---|---|---|---|
| insertion | random | 100 | 0.159 |
| insertion | random | 1000 | 17.775 |
| insertion | random | 10000 | 1953.708 |
| insertion | sorted | 100 | 0.007 |
| insertion | sorted | 1000 | 0.080 |
| insertion | sorted | 10000 | 0.878 |
| insertion | reversed | 100 | 0.315 |
| insertion | reversed | 1000 | 37.972 |
| insertion | reversed | 10000 | 3886.503 |
| insertion | nearly_sorted | 100 | 0.016 |
| insertion | nearly_sorted | 1000 | 0.574 |
| insertion | nearly_sorted | 10000 | 54.502 |
| insertion | duplicates | 100 | 0.138 |
| insertion | duplicates | 1000 | 17.368 |
| insertion | duplicates | 10000 | 1594.872 |
| merge | random | 100 | 0.080 |
| merge | random | 1000 | 1.129 |
| merge | random | 10000 | 15.288 |
| merge | sorted | 100 | 0.058 |
| merge | sorted | 1000 | 0.727 |
| merge | sorted | 10000 | 9.323 |
| merge | reversed | 100 | 0.061 |
| merge | reversed | 1000 | 0.750 |
| merge | reversed | 10000 | 9.874 |
| merge | nearly_sorted | 100 | 0.060 |
| merge | nearly_sorted | 1000 | 0.873 |
| merge | nearly_sorted | 10000 | 12.614 |
| merge | duplicates | 100 | 0.074 |
| merge | duplicates | 1000 | 1.040 |
| merge | duplicates | 10000 | 13.888 |

## Сопоставление с теорией

- **Insertion sort**, $O(n^2)$: при росте $n$ в 10 раз время на `random` растёт примерно в 100 раз ($17{,}8 \to 1954$ мс при $1000 \to 10000$). На `reversed` (худший случай) время вдвое больше, чем на `random`. На `sorted` время линейное, $O(n)$ ($0{,}08 \to 0{,}88$ мс). На `nearly_sorted` оно почти линейное.
- **Merge sort**, $O(n \log n)$: рост в 10 раз по $n$ даёт рост около $10 \cdot \frac{\log 10000}{\log 1000} \approx 13$ раз ($1{,}1 \to 15{,}3$ мс). Время почти не зависит от типа входа.
