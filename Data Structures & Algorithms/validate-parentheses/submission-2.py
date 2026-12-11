class Solution:
    def isValid(self, s: str) -> bool:
        
        # Iterate over the entire string
        # Push onto the stack when we see an opening brace
        # When we see a closing brace, see if the top of the stack has the matching opening brace
            # If NO then invalid
            # If YES then pop off the stack and keep going
        # If we've made it to the end of the string AND the stack is empty then return true because it is a valid string
        stack = []
        for c in s:
            if c == '{' or c == '(' or c == '[':
                stack.append(c)
            elif c == '}' and stack and stack[-1] == '{':
                stack.pop()
            elif c == ')' and stack and stack[-1] == '(':
                stack.pop()
            elif c == ']' and stack and stack[-1] == '[':
                stack.pop()
            else:
                return False
        return True if not stack else False