# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # We aim to make a modified DFS

        def dfs(root, left, right):
            # check only on root, recursively check others
            if root == None:
                return True

            if root.val >= right:
                return False
            
            if root.val <= left:
                return False

            
            if root.left != None and root.right != None:
                return dfs(root.left, left, root.val) and dfs(root.right, root.val, right)

            if root.left != None:
                return dfs(root.left, left, root.val)

            return dfs(root.right, root.val, right) 


        return dfs(root, float("-inf"), float("inf"))

