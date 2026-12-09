class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        for stuff in tokens:

            if stuff not in "+-*/":
                stack.append(int(stuff))

            else:
                b = stack.pop()
                a = stack.pop()

                if stuff == '+':
                    stack.append(a + b)

                elif stuff == '-':
                    stack.append(a - b)

                elif stuff == '*':
                    stack.append(a * b)

                elif stuff == '/':
                    stack.append(int(a / b))

        return stack[0]