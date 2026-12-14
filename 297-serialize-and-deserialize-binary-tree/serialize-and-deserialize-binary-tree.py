# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
from collections import deque
class Codec:

    def serialize(self, root):
        if root is None:
            return ""
        
        s = ""
        q = deque()
        q.append(root)

        while q:
            cur_node = q.popleft()                # pop front

            if cur_node is None:
                s += "#,"
            
            else:
                s += str(cur_node.val) + ","
            
            if cur_node is not None:
                q.append(cur_node.left)
                q.append(cur_node.right)

        return s
                
        

    def deserialize(self, data):
        if len(data) == 0:
            return None

        # serialize function ends with (,) so drop the empty last piece
        tokens = data.split(",")
        if tokens[-1] == "":
            tokens.pop()

        i = 0
        root = TreeNode(int(tokens[i]))
        i += 1

        q = deque()
        q.append(root)

        while q:
            node = q.popleft()

            # left child
            val = tokens[i]
            i += 1
            if val == "#":
                node.left = None
            else:
                left_node = TreeNode(int(val))
                node.left = left_node
                q.append(left_node)

            # right child
            val = tokens[i]
            i += 1
            if val == "#":
                node.right is None
            else:
                right_node = TreeNode(int(val))
                node.right = right_node
                q.append(right_node)

        return root
      

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))