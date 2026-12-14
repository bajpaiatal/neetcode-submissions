class Solution:
    def helper(self, r: int, c: int, board: List[List[str]], word: str, idx: str) -> bool:
        m, n = len(board), len(board[0])
        if idx==len(word):
            return True
        if r<0 or c<0 or r>=m or c>=n or board[r][c]!=word[idx]:
            return False
        bt = board[r][c]
        board[r][c] = '.'
        dr = [-1, 1, 0, 0]
        dc = [0, 0, -1, 1]
        for i in range(4):
            nr = r+dr[i]
            nc = c+dc[i]
            if self.helper(nr, nc, board, word, idx+1):
                board[r][c] = bt
                return True
        board[r][c] = bt
        return False


    def exist(self, board: List[List[str]], word: str) -> bool:
        if not word:
            return True
        if not board or not board[0]:
            return False
        m, n = len(board), len(board[0])
        for r in range(m):
            for c in range(n):
                if board[r][c]==word[0]:
                    if self.helper(r, c, board, word, 0):
                        return True
        return False