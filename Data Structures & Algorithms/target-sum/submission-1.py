class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}

        def dfs(i, summed):
            if (i, summed) in memo:
                return memo[(i, summed)]
            if i == len(nums):
                return int(summed == target)

            ways =  dfs(i + 1, summed + nums[i]) + dfs(i + 1, summed - nums[i])

            memo[(i, summed)] = ways
            return ways
            
        return dfs(0, 0)