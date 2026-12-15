from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid: 
            return 0
        
        rows, cols = len(grid), len(grid[0])
        count = 0
        dirs = [
            (-1, 0),
            (0, 1),
            (1, 0),
            (0, -1)
        ]
        

        def sink(r: int, c: int):
            grid[r][c] = '0'
            q = deque([(r, c)])

            while q:
                r, c = q.popleft()

                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '1':
                        q.append((nr, nc))
                        grid[nr][nc] = '0'

                    
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    count += 1
                    sink(r, c)

        return count

