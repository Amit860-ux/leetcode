# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        inorder = []
        cur = root
        while cur is not None:
            if cur.left == None:
                inorder.append(cur.val)
                cur = cur.right

            # Case 2: left of curr exist, move to rightmost guy and make thread
            
            else:
                prev = cur.left
                while prev.right and prev.right != cur:
                    prev = prev.right
                
                if prev.right is None:
                    prev.right = cur
                    cur = cur.left

                
                else:           # it comes back to the root itself
                    # This become prev.right = cur
                    prev.right = None
                    inorder.append(cur.val)
                    cur = cur.right

        return inorder

        