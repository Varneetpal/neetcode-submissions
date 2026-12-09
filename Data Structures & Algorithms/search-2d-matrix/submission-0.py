class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        row_left = 0
        row_right = len(matrix)

        col_left = 0
        col_right = len(matrix[0])

        while row_left <= row_right:
            mid_row = (col_left + col_right)//2

            if matrix[mid_row][0] > target:
                row_right -= 1
            elif matrix[mid_row][col_right] < target:
                row_left += 1

            else:
                while col_left <= col_right:
                    mid_col = (col_left + col_right)//2
                    if (matrix[mid_row][mid_col] == target):
                        return True

                    elif (matrix[mid_row][mid_col] > target):
                        col_right -= 1
                    
                    else:
                        col_left += 1
        return False
