class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        hashmap = {}

        for i,num in enumerate(numbers, start=1):
            hashmap[num] = i
        
        for i,num in enumerate(numbers, start=1):
            diff = target-num
            if diff in hashmap:
                return [i, hashmap[diff]]

