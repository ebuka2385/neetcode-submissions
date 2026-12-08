class Solution:
    def isValid(self, s: str) -> bool:

        hashmap = {
            "}": "{",
            "]": "[",
            ")":"("
        }

        stack = []

        for bracket in s:

            if bracket in hashmap: 
                if not stack or hashmap[bracket]!=stack[-1]:
                    return False
                stack.pop()
                    
            else:
                stack.append(bracket)

        return len(stack) == 0
