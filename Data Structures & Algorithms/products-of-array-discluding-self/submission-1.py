class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        return self.betterO1Solution(nums)
        n = len(nums)
        
        prefix = [1] * n
        suffix = [1] * n
        
        for i in range(1,n):
            prefix[i] = prefix[i-1]*nums[i-1]
        
        for i in range(n-2,-1,-1):
            suffix[i] = suffix[i+1]*nums[i+1]
        
        res = [1] * n
        for i in range(n):
            res[i] = prefix[i] * suffix[i]

        return res

    def betterO1Solution(self, nums:List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n

        # store prefix in res
        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        
        # multiply by the suffix
        suffix = 1
        for i in range(n-1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]

        return res


