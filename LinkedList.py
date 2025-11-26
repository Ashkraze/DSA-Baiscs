class Node:
    def __init__(self, data):
        #Blueprint of the LL. self.data holds a number
        self.data = data
        #points to the next node in the chain
        self.next = None

#this class manages all the nodes
class LinkedList:
    def __init__(self):
        #it is the first node of the chain therefore it is initialised with None
        self.head = None

    def insert_at_beginning(self, data):
        #makes a new box
        new_node = Node(data)
        #connect new box to old head
        new_node.next = self.head
        #now, new box becomes head
        self.head = new_node
    
    def insert_at_end(self, data):
        #setting up the next node
        new_node = Node(data)
        #when the LL is empty
        if not self.head:
            self.head = new_node
            return
        #when the LL is not empty
        current = self.head
        #iterate through all the elemetns until the last element
        while current.next:
            current = current.next
        #connecting the last node to our new node
        current.next = new_node

    def insert_after_value(self, target, data):
        current = self.head
        while current and current.data != target:
            current = current.next
        if not current:
            print(f"Value {target} not found in the list")
            return
        new_node = Node(data)
        new_node.next = current.next
        current.next = new_node

    def delete_value(self, target):
        if not self.head:
            print("Linkedlist is empty")
            return 
        
        if self.head.data == target:
            self.head = self.head.next
            return
        
        current = self.head
        while current.next and current.next.data != target:
            current = current.next

        if not current.next:
            print(f"Value {target} not found")
            return
        
        current.next = current.next.next   # ✅ fixed line

    def search(self, value):
        current = self.head
        #goes node by node to foind the value
        while current:
            if current.data == value:
                return True
            current = current.next
        return False
    
    #printing each node until there is None left
    def print_list(self):
        current = self.head
    
        if not current:
            print("Linkedlist is empty")
            return
    
        while current:
            print(current.data, end="->")
            current = current.next   # ✅ fixed line
        print("None")


if __name__ == '__main__':
    l1 = LinkedList()
    l1.insert_at_beginning(5)
    l1.insert_at_beginning(67)
    l1.insert_at_end(3)
    l1.print_list()
