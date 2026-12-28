class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        q = deque()

        time = 0
        fresh = 0
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 2:
                    q.append((row, col))
                if grid[row][col] == 1:
                    fresh += 1
        
        while fresh > 0 and q:
            for _ in range(len(q)):
                r, c = q.popleft()
            
                for dx, dy in dirs:
                    row = r + dx
                    col = c + dy

                    if (0 <= row < ROWS and
                        0 <= col < COLS and
                        grid[row][col] == 1):

                        grid[row][col] = 2
                        fresh -= 1
                        q.append((row, col))
            
            time += 1
        
        return time if fresh == 0 else -1