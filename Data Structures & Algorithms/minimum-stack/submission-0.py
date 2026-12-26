class MinStack:

    def __init__(self):
        self.stk = []
        
    def push(self, val: int) -> None:
        if self.stk and val > self.stk[-1][1]:
            new = [val, self.stk[-1][1]]
        else:
            new = [val, val]
        self.stk.append(new)

    def pop(self) -> None:
        if self.stk: self.stk.pop()
          
    def top(self) -> int:
        if self.stk: return self.stk[-1][0]
        

    def getMin(self) -> int:
        return self.stk[-1][1]