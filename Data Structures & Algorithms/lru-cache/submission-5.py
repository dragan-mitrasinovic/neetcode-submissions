class Node:
    def __init__(self, key: int, value :int) -> None:
        self.key, self.value = key, value
        self.next = self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        # left is most recent
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left
    
    def make_most_recent(self, key: int):
        old_most_recent = self.left.next
        if self.cache[key] == old_most_recent:
            return
            
        self.left.next = self.cache[key]

        if self.cache[key].next:
            self.cache[key].next.prev = self.cache[key].prev
            self.cache[key].prev.next = self.cache[key].next

        self.cache[key].next = old_most_recent
        self.cache[key].prev = self.left

        self.cache[key].next.prev = self.cache[key]
    
    def drop_least_recent(self):
        least_recent = self.right.prev
        del self.cache[least_recent.key]
        least_recent.prev.next = least_recent.next
        self.right.prev = least_recent.prev

    def get(self, key: int) -> int:
        if key in self.cache:
            self.make_most_recent(key)
            return self.cache[key].value
        
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].value = value
            self.make_most_recent(key)
            return
        
        self.cache[key] = Node(key, value)
        self.make_most_recent(key)

        if len(self.cache) > self.capacity:
            self.drop_least_recent()
        
