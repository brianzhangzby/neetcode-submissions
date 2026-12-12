from typing import List

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        
        for token in tokens:
            if token.lstrip('-').isdigit():  # Handle positive and negative integers
                stack.append(int(token))
            else:
                # Pop the last two numbers (num2 first, then num1)
                num2 = stack.pop()
                num1 = stack.pop()
                
                if token == '+':
                    stack.append(num1 + num2)
                elif token == '-':
                    stack.append(num1 - num2)
                elif token == '*':
                    stack.append(num1 * num2)
                elif token == '/':
                    # Use integer division with truncation toward zero
                    stack.append(int(num1 / num2))
        
        return stack[-1]
