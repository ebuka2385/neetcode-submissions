from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        sdict = defaultdict(int)

        if len(s) != len(t):
            return False 
        
        for letter in s:
            sdict[letter] += 1

        for letter in t:
            if letter in sdict:
                sdict[letter] -= 1
            else:
                return False
        
        for letter in sdict:
            if sdict[letter] > 0:
                return False 
        else:
            return True

