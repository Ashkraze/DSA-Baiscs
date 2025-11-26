def get_hash(key):
    hash = 0
    
    for char in key:
        hash =+ ord(char)

    return hash %100

#print(get_hash("asdf"))

class HashTable:
    def __init__(self):
        self.max = 100
        self.arr = [None for i in range(self.max)]

#hashing funcntion
    def get_hash(self, key):
        hash = 0
        for char in key:
            hash =+ ord(char)
        return hash %self.max

# we have setitem here but we could have used simple def add() here
    def __setitem__(self, key, value):
        h = self.get_hash(key)
        self.arr[h] = value

# similarly we could have used get() here but this power of python
    def __getitem__(self, key):
        h= self.get_hash(key)
        return self.arr[h]
    
    def __delitem__(self, key):
        h = get_hash(key)
        self.arr[h] = None



H1 = HashTable()

print(H1.get_hash("akash"))

#now since we have used encapsulated methods we can use the methods directly to set values
H1['ajay sigham'] = 4
H1['ram ji'] = 108
H1['akash'] = 18

#To fetch values we can use this directly
print(H1['ram ji'])

#to delete an item
del H1['ajay sigham']

print("after deletion",H1.arr)
