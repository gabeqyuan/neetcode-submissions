class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []
        for i, h in enumerate(heights):
            start = i 

            while stack and stack[-1][1] > h: #[2, 1]
                index, height = stack.pop()
                maxArea = max(height * (i - index), maxArea)
                start = index
            stack.append((start, h))
        for i, h in stack:
            n = len(heights)
            maxArea = max(maxArea, h * (n - i))
        return maxArea
            

