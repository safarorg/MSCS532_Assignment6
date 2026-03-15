from typing import Any, Optional, List


class Array:
    def __init__(self) -> None:
        self._data: List[Any] = []

    def insert(self, index: int, value: Any) -> None:
        self._data.insert(index, value)

    def append(self, value: Any) -> None:
        self._data.append(value)

    def delete(self, index: int) -> Any:
        return self._data.pop(index)

    def access(self, index: int) -> Any:
        return self._data[index]

    def __len__(self) -> int:
        return len(self._data)

    def __repr__(self) -> str:
        return f"Array({self._data!r})"


class Matrix:
    def __init__(self, rows: int, cols: int, default: Any = 0) -> None:
        self._rows = rows
        self._cols = cols
        self._data = [[default for _ in range(cols)] for _ in range(rows)]

    def access(self, row: int, col: int) -> Any:
        return self._data[row][col]

    def set(self, row: int, col: int, value: Any) -> None:
        self._data[row][col] = value

    def dimensions(self) -> tuple[int, int]:
        return self._rows, self._cols

    def __repr__(self) -> str:
        return "\n".join(str(row) for row in self._data)


class Stack:
    def __init__(self) -> None:
        self._data: List[Any] = []

    def push(self, value: Any) -> None:
        self._data.append(value)

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data[-1]

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def __len__(self) -> int:
        return len(self._data)

    def __repr__(self) -> str:
        return f"Stack({self._data!r})"


class Queue:
    def __init__(self, capacity: int = 1000) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._data: List[Optional[Any]] = [None] * capacity
        self._capacity = capacity
        self._head = 0
        self._tail = 0
        self._size = 0

    def enqueue(self, value: Any) -> None:
        if self._size == self._capacity:
            raise OverflowError("queue is full")
        self._data[self._tail] = value
        self._tail = (self._tail + 1) % self._capacity
        self._size += 1

    def dequeue(self) -> Any:
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        value = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        return value

    def is_empty(self) -> bool:
        return self._size == 0

    def __len__(self) -> int:
        return self._size

    def __repr__(self) -> str:
        return (
            f"Queue(size={self._size}, head={self._head}, "
            f"tail={self._tail}, data={self._data!r})"
        )


class Node:
    def __init__(self, value: Any, next: Optional["Node"] = None) -> None:
        self.value = value
        self.next = next

    def __repr__(self) -> str:
        return f"Node({self.value!r})"


class SinglyLinkedList:
    def __init__(self) -> None:
        self.head: Optional[Node] = None
        self.tail: Optional[Node] = None

    def insert_front(self, value: Any) -> None:
        new_node = Node(value, self.head)
        self.head = new_node
        if self.tail is None:
            self.tail = new_node

    def insert_end(self, value: Any) -> None:
        new_node = Node(value)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def delete_value(self, value: Any) -> bool:
        prev = None
        curr = self.head
        while curr is not None:
            if curr.value == value:
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next
                if curr is self.tail:
                    self.tail = prev
                return True
            prev = curr
            curr = curr.next
        return False

    def traverse(self) -> List[Any]:
        result: List[Any] = []
        curr = self.head
        while curr is not None:
            result.append(curr.value)
            curr = curr.next
        return result

    def __repr__(self) -> str:
        return " -> ".join(repr(v) for v in self.traverse())


class TreeNode:
    def __init__(self, value: Any) -> None:
        self.value = value
        self.children: List["TreeNode"] = []

    def add_child(self, child: "TreeNode") -> None:
        self.children.append(child)

    def __repr__(self) -> str:
        return f"TreeNode({self.value!r}, children={len(self.children)})"

