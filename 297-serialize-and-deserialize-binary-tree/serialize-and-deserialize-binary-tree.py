# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """
        
        curr = root 
        values = []

        def dfs(node):
            if not node:
                values.append('N')
                return
            
            values.append(str(node.val))

            dfs(node.left)
            dfs(node.right)

            return

        dfs(root)
        return "#".join(values)

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        i = 0
        values = data.split("#")

        def dfs():
            nonlocal i
            
            if values[i] == "N":
                i+= 1
                return None

            node = TreeNode(int(values[i]))
            i += 1

            node.left = dfs()
            node.right = dfs()

            return node

            
        return dfs()
        

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))