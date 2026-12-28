class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stk = []
        n = len(temperatures)
        res=[0]*n

        for i in range(n):

            while stk and temperatures[i] > stk[-1][0]:
                pos = stk[-1][1]
                res[pos] = i - pos
                stk.pop()

            
            stk.append([temperatures[i], i])

        return res
            
        