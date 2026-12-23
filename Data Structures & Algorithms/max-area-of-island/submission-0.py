class Solution:
    def bfs(self, r, c, grid, temp):
        grid[r][c] = -1
        temp += 1
        m, n = len(grid), len(grid[0])
        dr = [-1, 1, 0, 0]
        dc = [0, 0, -1, 1]
        for i in range(4):
            nr, nc = r+dr[i], c+dc[i]
            if nr>=0 and nc>=0 and nr<m and nc<n and grid[nr][nc]==1:
                temp = self.bfs(nr, nc, grid, temp)
        return temp

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        res = 0
        m, n = len(grid), len(grid[0])
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    temp = self.bfs(i, j, grid, 0)
                    res = max(res, temp)
        return res