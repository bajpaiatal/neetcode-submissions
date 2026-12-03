class Solution:
    def helper(self, ind: int, nums: List[int], temp: List[int], target: int) -> None:
        if target==0:
            self.res.append(temp.copy())
        for k in range(ind, len(nums)):
            if k!=ind and nums[k]==nums[k-1]:
                continue
            if nums[k] <= target:
                temp.append(nums[k])
                self.helper(k+1, nums, temp, target-nums[k])
                temp.pop()

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        self.res = []
        self.helper(0, candidates, [], target)
        return self.res