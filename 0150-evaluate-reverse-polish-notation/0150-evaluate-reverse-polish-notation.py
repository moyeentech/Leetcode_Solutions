
class Solution:
    def evalRPN(self, tokens):
        stack = []

        for i in tokens:
            if i not in "+-*/":
                stack.append(int(i))
            else:
                b = stack.pop()
                a = stack.pop()

                if i == "+":
                    stack.append(a + b)
                elif i == "-":
                    stack.append(a - b)
                elif i == "*":
                    stack.append(a * b)
                else:
                    stack.append(abs(a) // abs(b) * (-1 if a * b < 0 else 1))

        return stack[-1]
