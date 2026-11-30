class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        matches = []

        for i, num in enumerate(nums):
            # Can't start with a number greater than 0 because it won't sum to 0
            if num > 0:
                break

            # Skip duplicates
            if i > 0 and num == nums[i - 1]:
                continue

            # Start the two pointers
            # left: directly next to our "anchor" number
            # right: at the end
            l, r = i + 1, len(nums) - 1
            while l < r:
                sum = num + nums[l] + nums[r]

                # Too large, move the right down
                if sum > 0:
                    r -= 1
                # Too small, move the left pointer up
                elif sum < 0:
                    l += 1
                # Found a match, add it to the list
                else:
                    matches.append([num, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    # Skip duplicates
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return matches
