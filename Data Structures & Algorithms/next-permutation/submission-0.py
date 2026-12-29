class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        pivot = n - 1

        while pivot >= 1 and nums[pivot] <= nums[pivot - 1]:
            pivot -= 1
        
        if pivot > 0:
            i = n - 1
            while nums[i] <= nums[pivot - 1]:
                i -= 1
            
            nums[pivot - 1], nums[i] = nums[i], nums[pivot - 1]
        
        p1, p2 = pivot, n - 1

        while p1 < p2:
            nums[p1], nums[p2] = nums[p2], nums[p1]
            p1 += 1
            p2 -= 1