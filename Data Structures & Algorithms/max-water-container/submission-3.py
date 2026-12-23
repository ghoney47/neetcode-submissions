class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        i = 0
        j = len(heights) - 1

        while i < j:
            # area is smaller of the two bars * width
            res = max(res, min(heights[i], heights[j]) * (j - i))

            if heights[i] > heights[j]:
                j -= 1
            else:
                i += 1




        return res
