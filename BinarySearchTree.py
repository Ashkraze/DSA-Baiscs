#Binary search tree 

# A special type of tree where the elements have an order
#it is sorted from left to right and elements are unique

 
class Node:

    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

    def insert(self,data):
        #checking the root exists or not
        if self.data is None:
            #if root does not exist then set it to the data
            self.data = data
        
        else:
            if data < self.data:
                if self.left is None:
                    self.left = Node(data)
                else:
                    self.left.insert(data)
            elif data > self.data:
                if self.right is None:
                    self.right = Node(data)
                else:
                    self.right.insert(data)
    
def inOrderPrint(r):
    inOrderPrint(r.left)
    print(r.data)
    inOrderPrint(r.right)




if __name__ == "__main__":
    root = Node('g')
    root.insert('c')
    root.insert('b')
    root.insert('a')
    root.insert('e')
    root.insert('d')
    root.insert('f')
    root.insert('i')
    root.insert('h')
    root.insert('j')
    root.insert('k')