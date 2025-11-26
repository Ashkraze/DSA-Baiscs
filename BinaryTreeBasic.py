class Tree:
    def __init__(self, data):
        self.data = data
        self.children = None 
        self.right = None

root = Tree("Root")
nodeA = Tree("A")
nodeB = Tree("B")
nodeC = Tree("C")

root.left = nodeA
root.right = nodeB
nodeA.left = nodeC

print(f"Root Node : {root.data}")
print(f"Left child of Root: {root.left.data}")
print(f"Left to left child of Root: {root.left.left.data}")




        
        