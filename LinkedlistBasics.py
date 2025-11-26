class Node:
    def __init__(self,data):
        self.data = data
        self.next  = None

#1 creating Nodes
node1 = Node(1)
node2 = Node(41)
node3 = Node(31)
node4 = Node(12)

#2 how to manually make link multiple nodes to make a linked list
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = None

#printing a linkedlist
current = node1

while current is not None:
    print(current.data, end = "-->")
    current = current.next
print("None")


#traversing through a linked list
