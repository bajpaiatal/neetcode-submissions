class Solution:
    def helper(self, idx, n, temp):
        if idx==n:
            self.res.append(["".join(row) for row in temp])
            return
        for c in range(n):
            if not self.cols[c] and not self.left[idx+c] and not self.right[idx+n-1-c]:
                temp[idx][c] = 'Q'
                self.cols[c], self.left[idx+c], self.right[idx+n-1-c] = True, True, True
                self.helper(idx+1, n, temp)
                temp[idx][c] = '.'
                self.cols[c], self.left[idx+c], self.right[idx+n-1-c] = False, False, False

    def solveNQueens(self, n: int) -> List[List[str]]:
        if n==0:
            return []
        self.cols, self.left, self.right = [False]*n, [False]*(2*n-1), [False]*(2*n-1)
        self.res = []
        temp = [['.']*n for _ in range(n)]
        self.helper(0, n, temp)
        return self.res