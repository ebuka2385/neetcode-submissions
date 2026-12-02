from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anadict = defaultdict(list)

        for word in strs:
            anadict["".join(sorted(word))].append(word)
        
        return list(anadict.values())
