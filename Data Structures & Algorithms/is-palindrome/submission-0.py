class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = []

        for letter in s:
            if letter.isalnum():
                chars.append(letter)
        result = "".join(chars).lower()
        
        return result==result[::-1]