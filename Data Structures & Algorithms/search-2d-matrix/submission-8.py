class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if len(matrix) == 1 and len(matrix[0]) == 1:
            return matrix[0][0] == target
        lrow, rrow = 0, len(matrix)-1
        while lrow <= rrow:
            mrow = (lrow + rrow)//2
            if target == matrix[mrow][0] or target == matrix[mrow][-1]:
                return True
            elif target < matrix[mrow][0]:
                rrow = mrow-1
            elif target > matrix[mrow][-1]:
                lrow = mrow + 1
            else:
                lcol,rcol = 0,len(matrix[0])-1
                while lcol <= rcol:
                    mcol = (lcol+rcol)//2
                    if matrix[mrow][mcol] == target:
                        return True
                    elif matrix[mrow][mcol] < target:
                        lcol = mcol+1
                    else:
                        rcol = mcol - 1
                return False
        return False
        