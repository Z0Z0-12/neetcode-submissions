class Solution:
    def maxArea(self, heights: List[int]) -> int:
        right = len(heights) - 1
        left = 0
        maximum = 0

        while left < right:
            maximum = max(maximum, min(heights[left], heights[right]) * (right - left))

            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1


        return maximum
