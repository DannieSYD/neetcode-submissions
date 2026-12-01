class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # flatten the matrix into an array
        a = matrix[0]
        if len(matrix) > 1:
            for i in range(1, len(matrix)):
                a += matrix[i]
        
        if target == a[0] or target == a[-1]:
            return True

        if target < a[0] or target > a[-1]:
            return False

        # binary search along the flattened array
        l, r = 0, len(a)-1
        while l <= r:
            m = (l + r) // 2
            if target > a[m]:
                l = m + 1
            elif target < a[m]:
                r = m - 1
            else:
                return True
        
        return False



        