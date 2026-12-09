class Solution:
    def isValid(self, s: str) -> bool:
        s_arr = s.split()
        pairs = {
    ')': '(',
    '}': '{',
    ']': '['}
        stack = []
        for char in s_arr:
            if char in "({[":
                stack.append(char)
            elif char in ")}]":
                if not stack:
                    return False
                if stack[-1] == pairs[char]:
                    stack.pop()
                else:
                    return False
        if len(stack) == 0:
            return True
        else:
            return False
                



        