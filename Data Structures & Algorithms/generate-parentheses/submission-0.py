class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        
        def helper(open_c, closed_c, s):
            if len(s)==2*n:
                res.append(s)
                return
            if open_c < n:
                helper(open_c+1, closed_c, s+'(')
            if closed_c < open_c:
                helper(open_c, closed_c+1, s+')')

        helper(0, 0, "")
        return res