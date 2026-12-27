class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stk = []
        operators = "+-*/"

        for i in range(len(tokens)):
            if tokens[i] in operators:
                operand2 = int(stk.pop())
                operand1 = int(stk.pop())
                if tokens[i] == "+":
                    res = operand1 + operand2
                    stk.append(res)
                elif tokens[i] == "-":
                    res = operand1 - operand2
                    stk.append(res)
                elif tokens[i] == "*":
                    res = operand1 * operand2
                    stk.append(res)
                elif tokens[i] == "/":
                    res = operand1 / operand2
                    stk.append(res)
            else: stk.append(tokens[i])
        print(stk)
        return int(stk[0])

