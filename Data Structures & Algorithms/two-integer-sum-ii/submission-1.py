class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = {} # for storing the num -> index map

        # using enumerate to traverse the nums list with indexes
        for index, num in enumerate(numbers):
            num_to_find = target - num

            # assuming there is exactly one pair of indices that matches the condition. one of the first numbers that add up will be in the seen{}
            if(num_to_find in seen):
                return [seen[num_to_find], index+1]

            # storing each number with its index
            seen[num] = index+1