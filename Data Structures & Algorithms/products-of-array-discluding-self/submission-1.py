class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        postfix = []
        res = []
        for n in nums:
            if not prefix:
                prefix.append(n)
            else:
                prefix.append(prefix[-1]*n)
        
        for n in nums[::-1]:
            if not postfix:
                postfix.append(n)
            else:
                postfix.append(postfix[-1]*n)
        
        postfix = postfix[::-1]

        for i in range(len(nums)):
            if i == 0:
                res.append(postfix[1])
            elif i == len(nums) - 1:
                res.append(prefix[i-1])
            else:
                res.append(prefix[i-1] * postfix[i+1])
        
        return res
        