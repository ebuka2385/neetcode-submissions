class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        #numbers = [1,2,3,4], target = 3

        left = 0
        right = len(numbers)-1
        
        for num in numbers:
            while left < right:
                if (numbers[right]+numbers[left]) > target:
                    right-=1
                elif (numbers[right]+numbers[left])<target:
                    left+=1
                else:
                    return [left+1, right+1]
