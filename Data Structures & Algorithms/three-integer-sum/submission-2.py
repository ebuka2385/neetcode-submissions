class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        hashmap = {}
        seen = set()

        for i, num in enumerate(nums):
            hashmap[num] = i

        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                diff = 0 - (nums[i] + nums[j])

                if diff in hashmap and i != j and j != hashmap[diff] and i != hashmap[diff]:
                    seen.add(tuple(sorted([nums[i], nums[j], diff])))
        
        return [list(triplet) for triplet in seen]