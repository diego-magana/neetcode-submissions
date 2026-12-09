'''
For each day, find how many days until a warmer one. 
Checking every later day is O(n**2).
Rather, keep a stack of days still waiting for a warmer day.
When a new temp arrives, it resolves every waitind day that is colder,
and those are always on top of the stack.

The stack is monotonic decreasing: temps nevery increase from bottom to top.
A colder day can only sit above a warmer one, b/c warmer arrival would have popped it.
When today is warmer than the top, pop and resolve. 
Stop at the first waiting day that is not colder. 

Time: O(n). While looks nested, but each day is pushed once and popped once at most.
Space: O(n) for the stack.
Trace below: temperatures = [70, 72, 68, 65, 71, 75]  ->  [1, 4, 2, 1, 1, 0]
'''
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # Default 0: any day never resolved (no warmer day after it) stays 0.
        res = [0] * len(temperatures)
        stack = []  # (temp, idx) of unresolved days; idx to compute distance.

        for i, t in enumerate(temperatures):
            # while, not if: one warm day can resolve several waiting days at once.
            # 'stack and' prevents stack[-1] on an empty list.
            # stack[-1][0] = temp of the most recent waiting day.
            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop()  # tuple unpacking
                res[stackInd] = i - stackInd    # days waited = today - that day
            stack.append((t, i))                # today now waits for its own warmer day.
        # i=0 t=70: stack empty                        -> push   [(70,0)]
        # i=1 t=72: 72>70 pop (70,0): res[0]=1-0=1     -> push   [(72,1)]
        # i=2 t=68: 68>72? no                          -> push   [(72,1),(68,2)]
        # i=3 t=65: 65>68? no                          -> push   [(72,1),(68,2),(65,3)]
        # i=4 t=71: 71>65 pop (65,3): res[3]=4-3=1
        #           71>68 pop (68,2): res[2]=4-2=2
        #           71>72? no, stop                    -> push   [(72,1),(71,4)]
        # i=5 t=75: 75>71 pop (71,4): res[4]=5-4=1
        #           75>72 pop (72,1): res[1]=5-1=4     -> push   [(75,5)]
        # End: (75,5) is never resolved -> res[5] stays 0
        return res
        # -> [1, 4, 2, 1, 1, 0]         