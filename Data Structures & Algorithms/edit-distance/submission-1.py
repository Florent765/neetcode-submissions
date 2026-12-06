class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        def cost(a, b):
            return int(word1[a] != word2[b])

        m, n = len(word1), len(word2)
        distances = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(m + 1):
            distances[i][0] = i

        for j in range(n + 1):
            distances[0][j] = j

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                distances[i][j] = min(
                    distances[i][j - 1] + 1,
                    distances[i - 1][j] + 1,
                    distances[i -1][j - 1] + cost(i - 1, j - 1)
                )

        return distances[m][n]