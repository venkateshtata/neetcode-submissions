from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:

        if s=="":
            return False

        d = {"}": "{", ")": "(", "]": "["}

        stack = deque()

        for ch in s:

            if ch in d:

                if not stack or stack[-1] !=d[ch]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(ch)

        if stack:
            return False
        
        else:
            return True
        