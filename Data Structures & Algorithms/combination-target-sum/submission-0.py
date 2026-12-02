class Solution:
    def combine(self, nums, tarRes, cur, res, ind):
        # base case
        if tarRes == 0:
            res.append(list(cur))
            return
        if tarRes < 0 or ind >= len(nums):
            return
        
        # iterate with the same ind
        cur.append(nums[ind])
        self.combine(nums, tarRes - nums[ind], cur, res, ind)
        cur.pop()

        # iterate with the next ind
        self.combine(nums, tarRes, cur, res, ind + 1)

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        cur = []
        res = []
        ind = 0

        self.combine(nums, target, cur, res, ind)

        return res
        