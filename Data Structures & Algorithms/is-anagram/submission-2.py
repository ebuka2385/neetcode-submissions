from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        sdict = defaultdict(int)

        if len(s) != len(t):
            return False 
        
        for letter in s:
            sdict[letter] += 1

        for letter in t:
            sdict[letter] -= 1
            if sdict[letter] < 0:
                return False 
        else:
            return True

