class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        res = []
        num_zero = 0
        for n in nums:
            if n != 0:
                prod *= n
            else:
                num_zero += 1
        
        for n in nums:
            if not num_zero:
                res.append(prod // n)
            else:
                if n != 0 or num_zero > 1:
                    res.append(0)
                else:
                    res.append(prod)
        return res
        