class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l = 0
        r = len(heights) - 1
        maxArea = 0

        while l < r:
            width = abs(r - l)
            height = min(heights[l], heights[r])
            currArea = width * height
            if currArea > maxArea:
                maxArea = currArea
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1

        return maxArea

        # width = abs(l-r)
        # height = min(heights[l],heights[r])
        # currArea = width*height
        # maxArea = max(maxArea, currArea)
