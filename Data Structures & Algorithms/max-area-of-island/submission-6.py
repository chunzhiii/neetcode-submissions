class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        self.max_area = 0 
        rows = len(grid)
        cols = len(grid[0])
        self.current_area = 0
        def dfs(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or (i, j) in visited or grid[i][j] != 1:
                return
            visited.add((i, j))
            self.current_area += 1
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i, j) not in visited:
                    self.current_area = 0
                    dfs(i, j)
                    self.max_area = max(self.max_area, self.current_area)
        return self.max_area
