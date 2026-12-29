class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        if not nums:
            return [-1, -1]

        res = []

        l, r = 0, len(nums)

        while l < r:
            m = l + (r - l) // 2

            if nums[m] >= target:
                r = m
            else:
                l = m + 1
        
        if l >= len(nums) or nums[l] != target:
            return [-1, -1]
        
        res.append(l)
        r = len(nums)
        while l < r:
            m = l + (r - l) // 2

            if nums[m] > target:
                r = m
            else:
                l = m + 1
            
        res.append(l - 1)

        return res