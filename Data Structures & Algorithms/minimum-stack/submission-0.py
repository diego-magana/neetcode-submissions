'''
Intuition
A stack can't tell you its minimum in O(1). 
Scanning for it is O(n), and a single "current min" variable
breaks on pop, because you lose the previous minimum.
At that height: minStack[i] = min of stack[0..i]
The two stacks always have the same length and push/pop together,
so popping both automatically restores the previous minimum.

Time: O(1) for every operation  Space: O(n) for second stack.
Trace below: push(3), push(1), push(2), getMin, pop, pop, getMin
'''
class MinStack:
    def __init__(self):
        self.stack = []     # the actual values
        self.minStack = []  # minStack[i] = min of stack [0..i]

    def push(self, val: int) -> None:
        self.stack.append(val)
        # New min = smaller of val and the prev min (top of minStack).
        # if minStack is empty, there's no previous min 
        # so compare val with itself (the result is val).
        # if self.minStack guard prevents an IndexError on [-1].
        val = min(val, self.minStack[-1] if self.minStack else val)
        self.minStack.append(val)

    def pop(self) -> None:
        # Pop both so they stay aligned. 
        # New top of minStack is the min of whatever remains.
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]       # peek at the actual top value.

    def getMin(self) -> int:
        return self.minStack[-1]    # min of the whole stack, in O(11)

# Operation   stack       minStack    Returns
# push(3)     [3]         [3]         (empty -> min(3, 3) = 3)
# push(1)     [3, 1]      [3, 1]      (min(1, 3) = 1)
# push(2)     [3, 1, 2]   [3, 1, 1]   (min(2, 1) = 1: 2 isn't smaller, min carries forward)
# getMin()                            1
# pop()       [3, 1]      [3, 1]
# pop()       [3]         [3]          (1 is gone, min reverts to 3 automatically)
# getMin()                            3
