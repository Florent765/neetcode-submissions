class Solution:

    def __init__(self, w: List[int]):
        self.preS = [w[0]]
        for i in range(1, len(w)):
            self.preS.append(self.preS[i - 1] + w[i])

    def pickIndex(self) -> int:
        target = random.randint(0, self.preS[-1])
        l, r = 0, len(self.preS)

        while l < r:
            m = l + (r - l) // 2

            if self.preS[m] < target:
                l = m + 1
            else:
                r = m
        
        return l
        
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()