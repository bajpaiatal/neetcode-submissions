class Solution:
    def helper(self, ind: int, nums: List[int], temp: List[int], target: int) -> None:
        if target==0:
            self.res.append(temp.copy())
        for k in range(ind, len(nums)):
            if nums[k] <= target:
                temp.append(nums[k])
                self.helper(k, nums, temp, target-nums[k])
                temp.pop()

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.res = []
        self.helper(0, nums, [], target)
        return self.res