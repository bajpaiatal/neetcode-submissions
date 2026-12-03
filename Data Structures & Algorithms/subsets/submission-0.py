class Solution:
    def helper(self, ind: int, nums: List[int], temp: List[int]) -> None:
        self.res.append(temp.copy())
        for k in range(ind, len(nums)):
            temp.append(nums[k])
            self.helper(k+1, nums, temp)
            temp.pop()

    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        temp = []
        self.helper(0, nums, temp)
        return self.res