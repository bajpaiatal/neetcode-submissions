class Solution:
    def __init__(self):
        self.mp = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
        '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}

    def helper(self, idx, digits, temp):
        n = len(digits)
        if idx==n:
            self.res.append(temp)
            return
        val = self.mp[digits[idx]]
        for j in range(len(val)):
            temp += val[j]
            self.helper(idx+1, digits, temp)
            temp = temp[:-1]

    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        self.res = []
        self.helper(0, digits, "")
        return self.res