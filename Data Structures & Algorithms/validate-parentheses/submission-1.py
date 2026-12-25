class Solution:
    def isValid(self, s: str) -> bool:
        opening = "({["
        closing = ")}]"
        stk = []
        for ch in s:
            if ch in opening:
                stk.append(ch)
            elif stk and opening.find(stk[-1]) == closing.find(ch):
                stk.pop()
            else:
                return False
        return not stk