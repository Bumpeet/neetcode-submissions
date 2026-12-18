class Solution:
   def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        minPro = 1
        maxPro = 1

        for num in nums:
            tmp = maxPro*num
            maxPro = max(tmp, minPro*num, num)
            minPro = min(tmp, minPro*num, num)
            res = max(res, maxPro)
        return res
