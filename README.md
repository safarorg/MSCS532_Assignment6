# Assignment 6: Medians, Order Statistics, and Elementary Data Structures

This project implements selection algorithms (randomized and deterministic) and basic data structures in Python, along with a simple empirical comparison script.

## Project structure

- `selection.py` — randomized Quickselect and deterministic Median-of-Medians selection.
- `experiments_selection.py` — runs timing experiments comparing the two selection algorithms.
- `data_structures.py` — implementations of:
  - `Array` and `Matrix`
  - `Stack` and `Queue` (array-based)
  - `SinglyLinkedList` and `Node`
  - Optional `TreeNode` for rooted trees

## Running the selection experiments

From the `assignment6` directory:

```bash
python selection.py
python experiments_selection.py
```

The first command demonstrates both selection algorithms on a small example.  
The second command prints runtimes for different input sizes and distributions.

## Using the data structures

Example usage in Python:

```python
from data_structures import Array, Stack, Queue, SinglyLinkedList, Matrix

arr = Array()
arr.append(10)
arr.insert(0, 5)

stack = Stack()
stack.push(1)
stack.push(2)
top = stack.pop()

queue = Queue(capacity=10)
queue.enqueue("task1")
queue.enqueue("task2")
first = queue.dequeue()

ll = SinglyLinkedList()
ll.insert_end(1)
ll.insert_end(2)
ll.delete_value(1)

mat = Matrix(2, 3, default=0)
mat.set(0, 1, 5)
value = mat.access(0, 1)
```

You can create additional scripts or a notebook to exercise operations and collect timings for your report.

