class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            # Skip characters that aren't alphanumeric (periods and commas, etc)
            if not s[l].isalnum():
                l += 1
            elif not s[r].isalnum():
                r -= 1
            elif s[l].lower() != s[r].lower(): # Check to make sure the pointers match
                return False
            else:
                l += 1
                r -= 1

        return True