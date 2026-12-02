from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        frequency = []
        result = []

        for num in nums:
            freq[num] += 1
        
        for key,value in freq.items():
            frequency.append([value,key])

        answer = sorted(frequency, reverse=True)

        for pair in answer:
            result.append(pair[1])
        
        return result[:k]

    

            