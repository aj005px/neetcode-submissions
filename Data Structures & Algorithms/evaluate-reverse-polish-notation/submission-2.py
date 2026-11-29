class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token not in ["+", "-", "*", "/"]:
                stack.append(int(token))
            else:
                a = stack.pop()  # Right operand
                b = stack.pop()  # Left operand

                if token == "+":
                    ans = b + a
                elif token == "-":
                    ans = b - a
                elif token == "*":
                    ans = b * a
                else:
                    ans = int(b / a)  # Truncate towards zero

                stack.append(ans)

        return stack[-1]