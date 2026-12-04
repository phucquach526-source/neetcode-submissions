class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        map = {
            ')':'(', 
            ']':'[', 
            '}':'{'
        }
        for b in s:
            if (b =='(' or b == '[' or b == '{'):
                stack.append(b)
            else:
                if not stack or stack.pop() != map[b]:
                    return False
        return len(stack) ==0

        