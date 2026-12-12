class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if i.lstrip('-').isdigit():  # Handle positive and negative integers
                stack.append(int(i))
            else:
                num1, num2 = stack.pop(), stack.pop()
                if i == '+':
                    stack.append(num1+num2)
                elif i == '-':
                    stack.append(num2-num1)
                elif i == '*':
                    stack.append(num1*num2)
                elif i == '/':
                    stack.append(int(num2/num1))
        return stack[0]