class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_right = [0]*(len(nums)+1)
        left_right[0] = 1

        itr = 1
        for i in range(1, len(left_right)):
            itr = itr*nums[i-1]
            left_right[i]= itr

        itr = 1
        right_left = [0]*(len(nums)+1)
        right_left[-1]=1
        for i in range(len(right_left)-2,-1,-1):
            # print(i)
            itr = itr*nums[i]
            right_left[i] = itr


        res = [0]*len(nums)
        for i in range(len(nums)):
            res[i]=left_right[i]*right_left[i+1]

        return res


