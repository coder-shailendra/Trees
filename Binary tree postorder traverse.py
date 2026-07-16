class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def __init__(self):
        self.ans = []
    def postorder(self,root):
        if root is None:
            return
        self. postorder(root.left)
        self. postorder(root.right)
        self.ans.append(root.val)
    def  postorderTraversal(self, root):
        self.ans = []
        self. postorder(root) 
        return self.ans
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)
root.right.right = TreeNode(7)
obj = Solution()
result = obj.postorderTraversal(root)
print(result)
