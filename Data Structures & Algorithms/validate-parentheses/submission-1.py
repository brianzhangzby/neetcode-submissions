class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        left = {'(': 0, '[': 1, '{': 2}
        right = {')': 0, ']': 1, '}': 2}
        for i in s:
            if i in left:
                stack.append(i)
            else:
                if not stack or left[stack[-1]] != right[i]:
                    return False
                else:
                    stack.pop()
        if len(stack) == 0:
            return True
        return False
