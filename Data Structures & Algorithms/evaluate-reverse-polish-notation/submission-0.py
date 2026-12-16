'''
Intuition
Reverse Polish notation puts the operator after its operands:
"1 2 +" means 1 + 2. "1 2 + 3 *" means (1 + 2) * 3.
No parentheses needed b/c an operator applies to the two most recent values.
"Most recent" means a stack:
- Number: push it.
- Operator: pop two values, apply the operator, push the result back.
Result becomes an operand for later operators. At the end, one value remains. 

Order matters for - and /. The first pop is the right operand b/c it was pushed last:
"5 2 -", pop gives 2 then 5, and the answer is 5 - 2.

Time: O(n)      Space: O(n)
Trace below: tokens = ["1","2","+","3","*","4","-"]  ->  (1 + 2) * 3 - 4 = 5
'''
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for c in tokens:
            if c == "+":
                # + and * are commutative, so pop order doesn't matter.
                stack.append(stack.pop() + stack.pop())
            elif c == "-":
                # a = first pop = right operand, b = second pop = left operand. 
                # right side is evaluated left to right, so a gets the top.
                a, b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif c == "*":
                stack.append(stack.pop() * stack.pop())
            elif c == "/":
                a, b = stack.pop(), stack.pop()
                # Problem requires truncation toward zero. Python's // floors
                # which differs for negatives. Float div then int truncates.
                stack.append(int(float(b) / a))
            else:
                # Tokens are strings, convert numbers before pushing.
                # int() also handles negatives like "-11".
                stack.append(int(c))

        # "1"  push              [1]
        # "2"  push              [1, 2]
        # "+"  pop 2, 1 -> 3     [3]
        # "3"  push              [3, 3]
        # "*"  pop 3, 3 -> 9     [9]
        # "4"  push              [9, 4]
        # "-"  a=4, b=9 -> 9-4   [5]

        # A valid expression reduces to exactly one value.
        return stack[0]