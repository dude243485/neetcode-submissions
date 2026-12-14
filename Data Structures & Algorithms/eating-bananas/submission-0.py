def eats(rate : int, piles : List[int]) -> int:
    usedHours = 0
    for pile in piles:
        usedHours += (pile + rate -1) // rate
    return usedHours


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        lo, hi = 1, max(piles)
        minRate =  h

        while lo < hi:
            mid = (lo + hi) // 2

            if eats(mid, piles) <= h:
                hi = mid
            else:
                lo = mid + 1
            
        return lo
        



        

        
        