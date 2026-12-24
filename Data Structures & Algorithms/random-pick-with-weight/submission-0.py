class Solution:

    def __init__(self, w: List[int]):
        self.w = w
        self.random = []
        for i, weight in enumerate(w):
            self.random.extend([i] * weight)

    def pickIndex(self) -> int:
        idx = random.randint(0, len(self.random) - 1)
        return self.random[idx]
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()