# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def kthSmallest(root: Optional[TreeNode]) -> int:
            nonlocal k
            
            if not root:
                return -1
            
            left_return = kthSmallest(root.left)

            if left_return != -1:
                return left_return
            
            if k == 1:
                return root.val
            else:
                k -= 1
            
            right_return = kthSmallest(root.right)

            return right_return
        
        return kthSmallest(root)