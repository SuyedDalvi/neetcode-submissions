"""
given that sum of 3 numbers should be 0

num1 + num2 + num3 = 0
num1 + num2 = -num3 or num3 = -(num1 + num2)
num1 + num3 = -num2
num2 + num3 = -num1



"""
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # final result will be stored in res
        res=[]
        # inline sorting with list
        nums.sort()

        for index, number in enumerate(nums):
            # if first number is not less than or equal to 0, there will be no triplets that sum to 0
            if number > 0:
                break
            
            # after first number, do not identify triplets for the same number. this avoids duplicacy
            if index > 0 and number == nums[index - 1]:
                continue
                        
            left = index + 1
            right = len(nums)-1

            while (left < right):
                threeSum = number + nums[left] + nums[right]

                if threeSum == 0:
                    res.append([number,nums[left],nums[right]])
                    left +=1
                    right -=1
                    # to avoid duplicate triplets, move ahead such that the num is not repeated
                    while nums[left] == nums[left-1] and left < right:
                        left += 1
                elif threeSum > 0:
                    right -= 1
                else:
                    left += 1

        return res





   