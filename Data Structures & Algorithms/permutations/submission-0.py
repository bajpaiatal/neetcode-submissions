class Solution:
    def helper(self, ind: int, nums: List[int]) -> None:
        if ind==len(nums):
            self.res.append(nums.copy())
            return
        for k in range(ind, len(nums)):
            nums[k], nums[ind] = nums[ind], nums[k]
            self.helper(ind+1, nums)
            nums[k], nums[ind] = nums[ind], nums[k]

    def permute(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        self.helper(0, nums)
        return self.res