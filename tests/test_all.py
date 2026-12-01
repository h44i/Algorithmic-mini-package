from typing import Callable, List

import pytest

from algopack import (EmptyStackError, Stack, gcd_iter, gcd_rec,
                      insertion_sort, merge_sort)
from algopack.generators import GENERATORS

SORTS = [insertion_sort, merge_sort]


@pytest.mark.parametrize("sort", SORTS)
@pytest.mark.parametrize("data", [
    [], [1], [1, 2, 3], [3, 2, 1], [2, 1, 2, 1, 2], [-3, 5, -1, 0, -3],
])
def test_sorts(sort: Callable, data: List[int]) -> None:
    original = list(data)
    assert sort(data) == sorted(data)
    assert data == original  # вход не изменён


@pytest.mark.parametrize("sort", SORTS)
def test_wrong_type(sort: Callable) -> None:
    with pytest.raises(TypeError):
        sort(5)


@pytest.mark.parametrize("sort", SORTS)
def test_stable_and_key(sort: Callable) -> None:
    data = [(1, "a"), (0, "b"), (1, "c"), (0, "d")]
    assert sort(data, key=lambda p: p[0]) == [(0, "b"), (0, "d"), (1, "a"), (1, "c")]


@pytest.mark.parametrize("name", GENERATORS)
def test_generator_seed(name: str) -> None:
    gen = GENERATORS[name]
    assert gen(200, seed=1) == gen(200, seed=1)


@pytest.mark.parametrize("gcd", [gcd_iter, gcd_rec])
def test_gcd(gcd: Callable) -> None:
    assert gcd(48, 18) == 6
    assert gcd(0, 5) == 5
    with pytest.raises(ValueError):
        gcd(-1, 5)
    with pytest.raises(TypeError):
        gcd(1.5, 5)


def test_stack() -> None:
    s = Stack()
    assert not s and len(s) == 0
    with pytest.raises(EmptyStackError):
        s.pop()
    with pytest.raises(EmptyStackError):
        s.peek()
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and len(s) == 2 and s
    assert s.pop() == 2