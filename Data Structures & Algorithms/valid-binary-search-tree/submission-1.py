# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def isValidBSTRange(root: Optional[TreeNode], lower: int, higher: int) -> bool:
            if not root:
                return True
            
            left_balanced = isValidBSTRange(root.left, lower, root.val)
            right_balanced = isValidBSTRange(root.right, root.val, higher)

            return left_balanced and right_balanced and root.val < higher and root.val > lower

        return isValidBSTRange(root, float("-inf"), float("inf"))    
    