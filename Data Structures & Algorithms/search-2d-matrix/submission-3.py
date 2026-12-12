class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        l, r = 0, m*n-1
        # 6 // 4 + 6 mod 4= 2 + 3
        # 6 // 3 = 3
        

        # 10 // 4 = 2
        # 10 // 3 = 3
        while l <= r:
            mid = l + (r - l) // 2
            print((mid//n, mid % m), mid)
            if matrix[mid//n][mid % n] > target:
                r = mid - 1
            elif matrix[mid//n][mid % n] < target:
                l = mid + 1
            else:
                return True
        
        return False
                