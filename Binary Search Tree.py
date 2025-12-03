#Binary Search Tree

class BinarySearchTree:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
    
    def add_child(self,data):
        #if that data already exists then return 
        #Binary Search Tree cannot have similar elements
        if data == self.data:
            return
        
        if data < self.data:
            #add data to left subtree 
            if self.left:
                self.left.add_child(data)
            else:
                self.left = BinarySearchTree(data)

        else:
            #add data to right subtree
            if self.right:
                self.right.add_child(data)
            else:
                self.right = BinarySearchTree(data)
        
    def inorder_traversal(self):
        elements = []
        
        #visit left tree
        if self.left:
            elements += self.left.inorder_traversal()
        
        #visit root node
        elements.append(self.data)

        #visit right tree
        if self.right:
            elements += self.right.inorder_traversal()

        return elements
