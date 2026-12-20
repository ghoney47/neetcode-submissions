# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # modified DFS to find a node between min(p, q) <= p, q <= max(p, q)

        def dfs(root):
            if root == None:
                return

            if root.val >= min(p.val, q.val) and root.val <= max(p.val, q.val): return root
            
            if (root.val < p.val and root.val < q.val) or root.left == None:
                print(f"Going right on node {root.val}")
                return dfs(root.right)
            
            if (root.val > p.val and root.val > q.val) or root.right == None:
                print(f"Going left on node {root.val}")
                return dfs(root.left)
            

            
            return root
        
        return dfs(root)