class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # Initialize the output array with 0's because if there is never a warmer day then return 0 for that day
        res = [0] * len(temperatures)
        stack = [] # Store index of prev temperature

        for i, t in enumerate(temperatures):
            # Check to see if the current day would be warmer than our latest previous (top of the stack)
            while stack and t > temperatures[stack[-1]]:
                # If so pop it off, calculate it, and set it in the res array
                prev = stack.pop()
                res[prev] = i - prev

            stack.append(i) # 1. Always add the current number/index to the stack

        return res