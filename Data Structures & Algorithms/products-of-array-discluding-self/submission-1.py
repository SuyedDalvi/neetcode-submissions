# the solution strategy is prefix * suffix 

"""
[1,2,4,6]

left = [1,1,2,8] 
right = [48,24,6,1]
out = [48,24,12,8]

"""
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)
        left = 1

        for index in range(len(nums)):           
            output[index]=left
            left = left * nums[index]

        right = 1
        for index in range(len(nums)-1, -1, -1):
            output[index] = output[index] * right
            right = right * nums[index]

        return output




        