class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def solve(x):
            if x == 0:
                return 0
            if x in memo:
                return memo[x]
            
            best = 1e9
            for c in coins:
                if x - c >= 0:
                    best = min(best, solve(x - c) + 1)
            
            memo[x] = best

            return best

        res = solve(amount)
        return -1 if res >= 1e9 else res