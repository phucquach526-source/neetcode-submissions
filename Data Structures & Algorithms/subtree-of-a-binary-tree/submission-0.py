# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root: return False 
        if self.SameTree(root, subRoot): return True

        left = self.isSubtree(root.left, subRoot)
        right = self.isSubtree(root.right, subRoot)
        return left or right

    def SameTree(self, l, r):
        if not l and not r: return True
        if not l or not r or l.val != r.val: return False
        left = self.SameTree(l.left, r.left)
        right = self.SameTree(l.right, r.right)
        return left and right

        