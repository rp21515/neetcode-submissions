import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_k, max_k = 1, max(piles)
        res = max_k

        while min_k <= max_k:
            k = (max_k+min_k)//2
            h_curr = 0
            for pile in piles:
                h_curr += math.ceil(pile/k)
            if h_curr <= h:
                res = min(res, k)
                max_k = k-1
            else:
                min_k = k+1
        return res
        