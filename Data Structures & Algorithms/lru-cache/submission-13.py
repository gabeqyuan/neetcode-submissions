class LRUCache:
    class Node:
        def __init__(self, key, value):
            self.key = key
            self.value = value
            self.prev = None
            self.next = None
    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.LRU = self.Node(0,0) 
        self.MRU = self.Node(0,0)
        self.LRU.next = self.MRU
        self.MRU.prev = self.LRU

    def insert(self, node):
        prev = self.MRU.prev
        next_node = self.MRU
        node.next = next_node
        node.prev = prev 
        prev.next = node
        self.MRU.prev = node

    def remove(self, node):
        prev = node.prev
        next_node = node.next 
        prev.next = next_node
        next_node.prev = prev 

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        else:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
            

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].value = value
            self.remove(self.cache[key])
            self.insert(self.cache[key])
        else: 
            new = self.Node(key, value)
            self.cache[key] = new
            self.insert(self.cache[key])
            if len(self.cache) > self.capacity:
                remove_node = self.LRU.next
                self.remove(remove_node)
                del self.cache[remove_node.key]
            
