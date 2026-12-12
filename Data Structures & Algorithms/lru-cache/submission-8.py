class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cache = {}
        self.size = 0
        self.capacity = capacity
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.head.prev = None
        self.tail.prev = self.head
        self.tail.next = None

    def delete_node(self, node):
        prevnode = node.prev
        prevnode.next = node.next
        node.next.prev = prevnode

    def move_after_head(self, node):
        first = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = first
        first.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.delete_node(node)
            self.move_after_head(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.delete_node(node)
            self.move_after_head(self.cache[key])

        else:
            node = Node(key, value)
            self.cache[key] = node
            self.move_after_head(node)
            self.size += 1
            if self.size > self.capacity:
                del self.cache[self.tail.prev.key]
                self.delete_node(self.tail.prev)
                



        
