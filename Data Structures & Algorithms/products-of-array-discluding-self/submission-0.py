class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1,2,4,6]

        # [1,2,8,48]
        # [48,48,24,6]

        left_right = [0]*(len(nums)+1)
        left_right[0] = 1

        itr = 1
        for i in range(1, len(left_right)):
            itr = itr*nums[i-1]
            left_right[i]= itr
        # print(left_right)

        itr = 1
        right_left = [0]*(len(nums)+1)
        right_left[-1]=1
        for i in range(len(right_left)-2,-1,-1):
            # print(i)
            itr = itr*nums[i]
            right_left[i] = itr

        # [0,1,2,3,4]
        # [1,2,4,6]
        # [0,0,0,6,1]

        # print(right_left)

        res = [0]*len(nums)
        for i in range(len(nums)):
            # if i==0:
            #     res[i]=right_left[1]
            # elif i==len(nums)-1:
            #     res[i]=left_right[-2]
            # else:
            res[i]=left_right[i]*right_left[i+1]

        return res


