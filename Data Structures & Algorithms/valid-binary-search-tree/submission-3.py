class Solution:
    def isValidBST(self, root):
        prevlarge = float("-inf")

        def traverse(root):
            nonlocal prevlarge

            if not root:
                return True

            if not traverse(root.left):
                return False

            if root.val <= prevlarge:
                return False

            prevlarge = root.val

            return traverse(root.right)

        return traverse(root)