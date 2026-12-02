'''
Intuition
Brackets close in reverse order of opening.
The most recent opener must close first.
That's last-in, first-out i.e, a stack.
    Opener: push it (waiting to be closed).
    Closer: must match the opener on top. Match -> pop; otherwise invalid.
    End: stack must be empty (every opener was closed).

closeToOpen maps closer -> its opener b/c a closer is needed to look up its partner.

Time: O(n)  Space: O(n)
Trace below: s = "([]{})"  ->  True
'''
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []  # list as stack: append=push, pop=pop, [1]=peek to top
        closeToOpen = { ")" : "(", "]" : "[", "}" : "{" }

        for c in s:
            if c in closeToOpen:  # 'in' checks keys: is c a closer?
            # 'stack and ...' stops if stack is empty so
            # stack[-1] never raises an index error
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()     # matched pair
                else:
                    return False    # wrong opener on top, or nothing to close
            else:
                stack.append(c)     # opener: wait for its closer
        # '(' push ['(']      '[' push ['(','[']      ']' match, pop ['(']
        # '{' push ['(','{']  '}' match, pop ['(']   ')' match, pop []
        # Failures: "(]" mismatch | "]" empty stack | "((" leftovers at the end
        
        # empty list is falsy; same as 'return not stack'
        return True if not stack else False 