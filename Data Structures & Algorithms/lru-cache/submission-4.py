class Node:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        # Dummy Head
        self.head    = Node(float('inf'), -1)
        # Dummy Tail 
        self.tail    = Node(float('inf'), -1)
        # Lookup Table
        self.lookup  = {}

        # Initialize dummies
        self.head.prev = self.tail
        self.tail.next = self.head

        # Mit akarunk csinalni ? 
        # O(1) GET es PUT
        # GET -> megnezni benne vane es a sor elejere hozni ! -> Get-nel soha nem veszunk ki elemet, csak atrendexunk : 
        #   curr_node.prev = self.head
        #   curr_node.next = None
        #   self.head.next = curr_node
        #   self.head = curr_node

        # PUT -> meg kell nezni benne van-e !
        #  - ha igen akkor nem no a meret
        #  - ha nem, akkor no a merete ezert lehet hogy az utolsot ki kell vegyuk
        # 
        # Tartanek egy Hashmap-et ami mutatja hogy key -> Node
        # A node tartalmazza az elozot es utolsot is ! lenne az osztalyban egy self.head es self.tail talan, igy az utplsp elem torlese is O(1) lenne ! 
        # 

    def _remove(self, node: Node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_front(self, node: Node):
        self.head.prev.next = node
        node.prev = self.head.prev
        node.next = self.head
        self.head.prev = node

    def get(self, key: int) -> int:
        if key not in self.lookup:
            return -1

        curr_node = self.lookup[key]
        self._remove(curr_node)
        self._add_front(curr_node)

        return curr_node.val

    def put(self, key: int, value: int) -> None:
        # If key exists move to front
        if self.get(key) != -1:
            # Update value
            self.lookup[key].val = value
        # Otherwise
        else:
            # If capacity full
            if len(self.lookup) >= self.capacity:
                del self.lookup[self.tail.next.key]
                self._remove(self.tail.next)

            node = Node(key, value)
            self.lookup[key] = node
            self._add_front(node)
















