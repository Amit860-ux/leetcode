# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        preorder = []
        cur = root
        while cur:
            if cur.left is None:
                preorder.append(cur.val)
                cur = cur.right

            # Now thread creation process
            else:
                prev = cur.left
                while prev.right and prev.right != cur:
                    prev = prev.right
                
                if prev.right is None:
                    # Now put the cur in the preorder
                    prev.right = cur
                    preorder.append(cur.val)
                    cur = cur.left
                
                else:
                    # prev.right = cur
                    prev.right = None
                    cur = cur.right
                
        return preorder
        