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

            if leftMax < rightMax:
                left += 1
                leftMax = max(leftMax, height[left])

                total += leftMax - height[left]
            else:
                right -= 1
                rightMax = max(rightMax, height[right])

                total += rightMax - height[right]
            
        return total


