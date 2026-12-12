# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        def traverse(root, maxpath):
            nonlocal res
            if not root:
                return

            if root.val >= maxpath:
                res += 1

            if root.val > maxpath:
                maxpath = root.val
            
            traverse(root.left, maxpath)
            traverse(root.right, maxpath)
        
        traverse(root, root.val)

        return res

