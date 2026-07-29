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


min_stack = MinStack()
min_stack.push(-2)
min_stack.push(0)
min_stack.push(-3)
print(min_stack.get_min())  # Returns -3
min_stack.pop()
print(min_stack.top())  # Returns 0
print(min_stack.get_min())  # Returns -2

# python 155-medium-min-stack.py
