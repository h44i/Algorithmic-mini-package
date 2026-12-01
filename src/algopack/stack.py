"""Стек (LIFO)."""
from typing import Generic, List, TypeVar

T = TypeVar("T")


class EmptyStackError(Exception):
    """Операция pop/peek над пустым стеком."""


class Stack(Generic[T]):
    """Стек: push, pop, peek, len(), bool()."""

    def __init__(self) -> None:
        self._items: List[T] = []

    def push(self, item: T) -> None:
        """Добавляет элемент на вершину."""
        self._items.append(item)

    def pop(self) -> T:
        """Снимает и возвращает верхний элемент. EmptyStackError, если пуст."""
        if not self._items:
            raise EmptyStackError("pop из пустого стека")
        return self._items.pop()

    def peek(self) -> T:
        """Возвращает верхний элемент, не снимая. EmptyStackError, если пуст."""
        if not self._items:
            raise EmptyStackError("peek пустого стека")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)
