class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        # nums = [1,3,7,10] 
        # nums = [-1,0,1,2,3]

        product = 1
        zero_count = 0
        output = []

        for num in nums:
            if num != 0:
                product = product * num
            else:
                zero_count += 1

        for i in range(len(nums)):
            if nums[i]== 0 and zero_count == 1:
                output.append(product)
            elif zero_count > 0:
                output.append(0)
            else:
                kam = product // nums[i]
                output.append(kam)

        return output
