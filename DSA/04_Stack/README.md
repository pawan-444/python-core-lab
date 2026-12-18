# Stack

## 1. Introduction

A Stack is a linear data structure that follows the LIFO (Last In, First Out) principle.

This means the element inserted last is the first one to be removed.

A common real-world example is a stack of plates, where the last plate placed on top is removed first.

## 2. Working Principle

Stack operations are performed at one end, called the **Top**.

The most recently inserted element remains at the top of the stack.

The implementation uses Python's built-in list to maintain stack elements, with the last list element representing the top of the stack.

## 3. Basic Operations

| Operation | Description |
|---|---|
| is_empty() | Checks whether the stack is empty. |
| push(item) | Adds an element to the top of the stack. |
| pop() | Removes and returns the top element. |
| peek() | Returns the top element without removing it. |
| __str__() | Returns the string representation of the stack. |

The implementation returns `None` when `pop()` or `peek()` is called on an empty stack.

## 4. Implementation

Python implementation is available in `stack.py`.

The implementation uses a Python list internally to store stack elements.

- `push()` uses list append to add an element.
- `pop()` removes the last element.
- `peek()` accesses the last element without removing it.
- `is_empty()` checks whether the stack contains any elements.

The implementation follows the LIFO principle.

## 5. Complexity Analysis

| Operation | Time Complexity |
|---|---|
| is_empty() | O(1) |
| push(item) | O(1) amortized |
| pop() | O(1) |
| peek() | O(1) |
| Display / String Conversion | O(n) |

**Space Complexity:** O(n) for storing n elements.

## 6. Important Points

- Stack follows the LIFO (Last In, First Out) principle.
- Insertion and deletion happen at the top.
- Push adds an element.
- Pop removes and returns the top element.
- Peek returns the top element without removing it.
- Attempting to pop or peek an empty stack returns `None` in this implementation.
- Python lists can be used to implement a Stack efficiently.

## 7. Applications of Stack

- Function calls and recursion.
- Undo and redo operations.
- Expression evaluation.
- Parentheses matching.
- Backtracking.
- Browser history navigation.