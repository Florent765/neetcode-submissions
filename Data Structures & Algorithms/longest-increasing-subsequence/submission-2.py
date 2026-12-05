class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)
        
        for k in range(len(nums)):
            dp[k] = 1
            for i in range(k):
                if nums[i] < nums[k]:
                    dp[k] = max(dp[k], dp[i] + 1)
        
        return max(dp)