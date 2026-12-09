class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        row_left = 0
        row_right = m-1

        col_left = 0
        col_right = len(matrix[0])-1

        # O(log m + log n) = log mn time comp because we eliminate options as we go

        while row_left <= row_right:
            mid_row = (row_left + row_right)//2

            if matrix[mid_row][0] > target:
                row_right = mid_row - 1
            elif matrix[mid_row][n-1] < target:
                row_left = mid_row + 1
            
            else: # Case where the target should be at and if not there then False
                while col_left <= col_right:
                    mid_col = (col_left + col_right)//2
                    if (matrix[mid_row][mid_col] == target):
                        return True

                    elif (matrix[mid_row][mid_col] > target):
                        col_right = mid_col - 1
                    
                    else:
                        col_left = mid_col + 1
                return False
        return False
