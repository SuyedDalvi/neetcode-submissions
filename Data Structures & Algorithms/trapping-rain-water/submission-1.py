"""
i had to brainstrorm this on a notebook, and referred to 2 pointer solution idea
"""

class Solution:
    def trap(self, height: List[int]) -> int:
        total=0
        left=0
        right=len(height)-1

        leftMax=height[left]
        rightMax=height[right]

        while left < right:
            # if left sides tallest Wall is smaller that right sides tallest Wall then shift left otherwise shift right

            if leftMax < rightMax:
                left += 1
                # identify the new tallest on the left side
                leftMax = max(leftMax, height[left])
                # add water at this position to the total
                total += leftMax - height[left]
            else:
                right -= 1
                # identify the new tallest on right side
                rightMax = max(rightMax, height[right])
                # add water at this position to the total
                total += rightMax - height[right]
            
        return total


