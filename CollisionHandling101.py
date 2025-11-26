def get_hash(key):
    hash = 0
    
    for char in key:
        hash += ord(char)

    return hash %100

#print(get_hash("asdf"))

class HashTable:
    def __init__(self):
        self.max = 10
        self.arr = [[] for i in range(self.max)]

#hashing funcntion
    def get_hash(self, key):
        hash = 0
        for char in key:
            hash =+ ord(char)
        return hash %self.max

# we have setitem here but we could have used simple def add() here
    def __setitem__(self, key, value):
        h = self.get_hash(key)
        found = False
        for idx, element in enumerate(self.arr[h]):
            if len(element) == 2 and element[0] == key:
                print("element",element)
                print("element[0]",element[0])
                print("element",element)
                
                self.arr[h][idx] = (key,value)
                found = True
                break   
        if not found:
                self.arr[h].append((key,value))


       
# similarly we could have used get() here but this power of python
    def __getitem__(self, key):
        h= self.get_hash(key)

        for  element in self.arr[h]:
            if element[0] == key:
                return element[1]
        

    def __delitem__(self, key):
        h = self.get_hash(key)
        for index, element in enumerate(self.arr[h]):
            if element[0] == key:
                del self.arr[h][index]



h1 = HashTable()

h1['march 6'] = 123
h1['march 17'] = 122
h1['march 7'] = 23
h1['march 8'] = 20
h1['march 9'] = 27
h1['march 10'] = 123
h1['march 11'] = 223

print(h1.arr)


print("March 6",h1['march 6'])
print("March 17",h1['march 17'])


del h1['march 17']

print(h1.arr)