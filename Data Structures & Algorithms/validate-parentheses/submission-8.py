class Solution:
    def isValid(self, s: str) -> bool:

        hashmap = {
            "}": "{",
            "]": "[",
            ")":"("
        }

        stack = []

        for bracket in s:

            if stack and bracket in hashmap: 
                if hashmap[bracket]==stack[-1]:
                    stack.pop()
                
                else:
                    return False
                    
            else:
                stack.append(bracket)

        return len(stack) == 0
