from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2**32 - 1
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        q = deque()
        def update(i, j, val):
            if i < 0 or i >= rows or j < 0 or j >= cols or grid[i][j] == -1 or (i, j) in visited:
                return
            visited.add((i, j))
            grid[i][j] = val
            q.append((i, j))

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append((i, j))
                    visited.add((i, j))
        while q:
            for _ in range(len(q)):
                i, j = q.popleft()
                cur = grid[i][j]
                update(i + 1, j, cur + 1)
                update(i - 1, j, cur + 1)
                update(i, j + 1, cur + 1)
                update(i, j - 1, cur + 1)
        return



            
            