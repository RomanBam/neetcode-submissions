class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        b = stack.pop()
        a = stack.pop()

        if op == '+':
            stack.append(a + b)
        elif op == '-':
            stack.append(a - b)
        elif op == '*':
            stack.append(a * b)
        elif op == '/':
    # Truncate towards zero using int() on float division
            stack.append(int(a / b))

