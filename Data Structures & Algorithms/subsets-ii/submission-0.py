class Solution:
    def helper(self, ind: int, nums: List[int], temp: List[int]) -> None:
        self.res.append(temp.copy())
        for k in range(ind, len(nums)):
            if k!=ind and nums[k]==nums[k-1]:
                continue
            temp.append(nums[k])
            self.helper(k+1, nums, temp)
            temp.pop()

    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        self.res = []
        self.helper(0, nums, [])
        return self.res