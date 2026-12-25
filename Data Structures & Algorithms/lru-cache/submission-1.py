class Node:

    def __init__(self, ky, val):
        self.ky, self.val = ky, val
        self.prev, self.nxt = None, None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.mp = {}
        # head next is least recently used
        self.head = Node(float('-inf'), float('-inf'))
        # tail prev is most recently used
        self.tail = Node(float('inf'), float('inf'))
        self.head.nxt = self.tail
        self.tail.prev = self.head
    
    # insert at most recently used pos
    def insertMRU(self, node: Node) -> None:
        prv = self.tail.prev
        prv.nxt, self.tail.prev = node, node
        node.nxt, node.prev = self.tail, prv

    
    def remove(self, node: Node) -> None:
        prv, nx = node.prev, node.nxt
        prv.nxt, nx.prev = nx, prv

    def get(self, key: int) -> int:
        # key - Node pair
        if key in self.mp:
            # put the node to most recently pos
            cur = self.mp[key]
            self.remove(cur)
            self.insertMRU(cur)
            return cur.val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.mp:
            self.remove(self.mp[key])
        self.mp[key] = Node(key, value)
        self.insertMRU(self.mp[key])
        # remove least recently used key
        if len(self.mp) > self.cap:
            lru = self.head.nxt
            self.remove(lru)
            # actual deletion from underline map
            del self.mp[lru.ky]
