"""
recap 2 sum

seen = {} # seen[num] = index

next_num_to_find = target - num[index]

if(next_num_to_find in seen):
    return [seen[next_num_to_find], index]

tar = 3
[1,2,3,4]
R1: 
 left = smallest_ptr = 0
 right = highest_ptr = len(numbers) - 1
 
 do:
    if numbers[left] + numbers[right] < target :
        move left by +1
    if numberes[left] + numbers[right] > target :
        move right by -1
    if numbers[left] + numbers[right] = target:
        return [left, right]
 until left!=right

"""

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = {}
        largest_ptr = len(numbers)-1 # largest number is at last index
        smallest_ptr = 0 # smallest number is at 0 index

        while smallest_ptr != largest_ptr:
            addition = numbers[smallest_ptr] + numbers[largest_ptr]
            if addition < target:
                smallest_ptr += 1
            if addition > target:
                largest_ptr -= 1
            if addition == target:
                return [smallest_ptr + 1, largest_ptr + 1]
        
        return []

