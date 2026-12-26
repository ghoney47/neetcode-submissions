class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # check the last element in the array and then see if we need to move to the next row
        
        i = 0

        # finding row
        while i < len(matrix):
            if target >= matrix[i][0] and target <= matrix[i][-1]:
                for j in range(len(matrix[i])):
                    if matrix[i][j] == target:
                        return True
                return False
            else:
                i += 1

                
        
        return False
            