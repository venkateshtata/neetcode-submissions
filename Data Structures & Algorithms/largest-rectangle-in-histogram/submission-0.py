class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        best = 0

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                prev_start, prev_h = stack.pop()

                best = max(best, prev_h * (i - prev_start))
                start = prev_start

            stack.append((start, h))

        for start, h in stack:
            best = max(best, h * (len(heights) - start))

        return best

