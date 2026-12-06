class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        l=0
        r=1
        maxCount = 1

        if not s:
            return 0

        hashset = set(s[0])

        while r < len(s):
            count = r-l+1

            if s[r] in hashset:
                hashset.remove(s[l])
                l += 1
                count -= 1

            else:
                hashset.add(s[r])
                maxCount = max(maxCount, count)
                r += 1
                
        return maxCount

        # s="pwwkew"
        # l=3, r=5, count=3, max=3, set=(ke), n=7


        # s = "zxyzxyz"
        # s="dvdf"

