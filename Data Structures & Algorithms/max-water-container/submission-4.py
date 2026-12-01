class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        max_area = 0

        while l < r:
            length = r - l # The width of the container is the bottom line
            height = min(heights[l], heights[r]) # Take the shorter of the two because that would be the max the water could contain without spilling over
            
            area = length * height

            max_area = max(max_area, area)

            # Pick the pointer to move in order to try and find a larger area
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return max_area