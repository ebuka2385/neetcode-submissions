class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums) + 1
        prefix = [1] * n
        postfix = [1] * n
        
        output = [1] * len(nums)

        product = 1
        for i in range(1, n):
            product *= nums[i-1]
            prefix[i] = product 
        
        product = 1
        for i in range(len(nums)-1, -1, -1):
            product *= nums[i]
            postfix[i] = product 

        for i in range(len(nums)):
            output[i] = prefix[i]* postfix[i+1]

        return output


