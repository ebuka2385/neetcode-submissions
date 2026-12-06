class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        l=0
        r=1
        maxCount = 1

        if not s:
            return 0

        hashset = set(s[0])

        while r < len(s):
    
            if s[r] in hashset:
                hashset.remove(s[l])
                l += 1

            else:
                count = r-l+1
                hashset.add(s[r])
                maxCount = max(maxCount, count)
                r += 1
                
        return maxCount