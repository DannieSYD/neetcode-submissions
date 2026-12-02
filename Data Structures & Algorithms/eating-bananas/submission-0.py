class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # res uppper bound, edge case
        if h == len(piles):
            return max(piles)
        
        # binary search between [1, max(piles)]
        l, r = 1, max(piles)
        res = r
        while l <= r:
            m = (l + r) // 2
            h_m = 0
            for p in piles:
                h_m += math.ceil(p / m)

            if h_m <= h:
                r = m - 1
                res = min(res, m)
            else:
                l = m + 1
        
        return res
