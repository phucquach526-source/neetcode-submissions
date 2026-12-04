class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        maps = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        for b in s:
            if b in maps:
                if not stack or stack.pop() != maps[b]:
                    return False
            else:
                stack.append(b)

        return len(stack) ==0
         