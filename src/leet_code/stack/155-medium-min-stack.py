# Design a stack that supports push, pop, top,
# and retrieving the minimum element in constant time
# Implement the MinStack class:
# MinStack() initializes the stack object
# void push(int val) pushes the element val onto the stack
# void pop() removes the element on the top of the stack
# int top() gets the top element of the stack
# int getMin() retrieves the minimum element in the stack
# You must implement a solution with O(1) time complexity
# for each function

import unittest


class MinStack:
    def __init__(self) -> None:
        self.stack = []  # Main stack to store the elements
        self.min_stack = []  # Stack to store the minimum values

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:
        if self.stack and self.stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]
        raise IndexError("Stack is empty")

    def get_min(self) -> int:
        if self.min_stack:
            return self.min_stack[-1]
        raise IndexError("Min Stack is empty")


class TestMinStack(unittest.TestCase):
    def setUp(self) -> None:
        self.stack = MinStack()

    def test_leetcode_example(self) -> None:
        self.stack.push(-2)
        self.stack.push(0)
        self.stack.push(-3)
        self.assertEqual(self.stack.get_min(), -3)
        self.stack.pop()
        self.assertEqual(self.stack.top(), 0)
        self.assertEqual(self.stack.get_min(), -2)

    def test_get_min_after_each_push(self) -> None:
        # the minimum goes down, stays, repeats (3 twice) and goes down again
        values = [5, 3, 7, 3, 1, 8]
        for i, val in enumerate(values):
            self.stack.push(val)
            with self.subTest(pushed=values[: i + 1]):
                self.assertEqual(self.stack.top(), val)
                self.assertEqual(self.stack.get_min(), min(values[: i + 1]))

    def test_get_min_after_each_pop(self) -> None:
        # popping the minimum restores the previous one; popping one of two
        # equal minimums (3) keeps the other
        values = [5, 3, 7, 3, 1, 8]
        for val in values:
            self.stack.push(val)
        for size in range(len(values) - 1, 0, -1):
            self.stack.pop()
            with self.subTest(remaining=values[:size]):
                self.assertEqual(self.stack.top(), values[size - 1])
                self.assertEqual(self.stack.get_min(), min(values[:size]))

    def test_empty_stack(self) -> None:
        for method in (self.stack.top, self.stack.get_min):
            with self.subTest(method=method.__name__):
                self.assertRaises(IndexError, method)

    def test_empty_again_after_popping_everything(self) -> None:
        self.stack.push(1)
        self.stack.pop()
        with self.assertRaises(IndexError):
            self.stack.get_min()


if __name__ == "__main__":
    unittest.main()


"""
uv run python src/leet_code/stack/155-medium-min-stack.py
"""
