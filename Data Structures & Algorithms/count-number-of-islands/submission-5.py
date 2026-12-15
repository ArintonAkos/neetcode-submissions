from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid: 
            return 0
        
        rows, cols = len(grid), len(grid[0])
        num_islands = 0
        dirs = [
            (-1, 0),
            (0, 1),
            (1, 0),
            (0, -1)
        ]
        

        def flood_fill(i: int, j: int):
            to_visit = deque([(i, j)])
            grid[i][j] = '0'

            while to_visit:
                i, j = to_visit.popleft()

                for dir_i, dir_j in dirs:
                    x_i, x_j = i + dir_i, j + dir_j
                    if x_i < 0 or x_j < 0 or x_i >= rows or x_j >= cols:
                        continue

                    if grid[x_i][x_j] == '0':
                        continue

                    to_visit.append((x_i, x_j))
                    grid[x_i][x_j] = '0'
                    
        for i, row in enumerate(grid):
            for j, val in enumerate(row):
                if val == '1':
                    num_islands += 1
                    flood_fill(i, j)

        return num_islands

