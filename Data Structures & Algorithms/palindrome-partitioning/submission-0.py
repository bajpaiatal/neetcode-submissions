class Solution:
    def isPalindrome(self, s, i, j):
        while i<j:
            if s[i]!=s[j]:
                return False
            i += 1
            j -= 1
        return True

    def helper(self, idx, s, temp):
        n = len(s)
        if idx==n:
            self.res.append(temp.copy())
            return
        for k in range(idx, n):
            if self.isPalindrome(s, idx, k):
                st = s[idx:k+1]
                temp.append(st)
                self.helper(k+1, s, temp)
                temp.pop()

    def partition(self, s: str) -> List[List[str]]:
        if not s:
            return [[]]
        self.res = []
        temp = []
        self.helper(0, s, temp)
        return self.res