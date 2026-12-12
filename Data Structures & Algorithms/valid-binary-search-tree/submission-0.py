# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.res = True
    
    def traverse(self, root, minbound, maxbound):
        if root is None:
            return
        
        if root.val <= minbound or root.val >= maxbound:
            self.res = False
            return
        
        self.traverse(root.left, minbound, root.val)
        self.traverse(root.right, root.val, maxbound)


    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        self.traverse(root, float('-inf'), float('inf'))
        return self.res
    