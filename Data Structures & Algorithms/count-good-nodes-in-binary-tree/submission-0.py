# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_count = 0

        def traverse(root: TreeNode, max_so_far: int) -> None:
            nonlocal good_count
            if not root:
                return
            
            if root.val >= max_so_far:
                good_count += 1
            
            traverse(root.left, max(max_so_far, root.val))
            traverse(root.right, max(max_so_far, root.val))
            

        traverse(root, float("-inf"))
        return good_count