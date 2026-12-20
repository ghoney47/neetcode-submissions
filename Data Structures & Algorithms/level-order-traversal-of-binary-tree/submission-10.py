# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root == None:
            return []


        if root.right == None and root.left == None:
            print(f"One node {root.val}")
            res = []
            res.append([root.val])
            return res


        # BFS
        # build the level list 
        # then when Q is empty we add the entire level list to the Q
        res = []
        dq = deque([root])

        # adding root initially to the first level
        res.append([root.val])
        level = []
        level_vals = []

        # BFS begins building in the second level
        while len(dq) > 0:
            curr = dq.popleft()


            if curr.left != None:
                level.append(curr.left)
                level_vals.append(curr.left.val)
            if curr.right != None:
                level.append(curr.right)
                level_vals.append(curr.right.val)   


            if len(level) == 0 and len(dq) == 0:
                break
            

            # only increase dq when dq is empty, and then add the level list
            if len(dq) == 0:
                # level list becomes the dq
                dq = deque(level)
                # add level to the res
                res.append(level_vals)
                # reset the level list
                level = []
                level_vals = []

        return res
            
            

        