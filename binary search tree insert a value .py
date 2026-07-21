class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
class BinarySearchTree:
    def insert(self, root, data):
        if root is None:
            return Node(data)
        if data < root.data:
            root.left = self.insert(root.left, data)
        elif data > root.data:
            root.right = self.insert(root.right, data)
        return root
    def inorder(self, root):
        if root is None:
            return
        self.inorder(root.left)
        print(root.data, end=" ")
        self.inorder(root.right)
tree = BinarySearchTree()
root = None
root = tree.insert(root, 50)
root = tree.insert(root, 30)
root = tree.insert(root, 70)
root = tree.insert(root, 20)
root = tree.insert(root, 40)
root = tree.insert(root, 60)
root = tree.insert(root, 80)
print("Inorder Traversal:")
tree.inorder(root)