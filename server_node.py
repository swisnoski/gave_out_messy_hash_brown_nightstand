import hashlib

ID_SPACE_SIZE = 1 << 160


class Node:
    def __init__(self, address):
        self.address = address
        address_bytes = address.encode("utf-8") if isinstance(address, str) else address
        self.id = int.from_bytes(hashlib.sha1(address_bytes).digest(), "big")
        self.successor = self
        self.predecessor = None
        self.finger_table = []
        self.data = {}

    # def find_successor_scratch(self, target_hash):
    #     """
    #     Looks for the successor in finger table or hash table.
    #     """
    #     # If predecessor < target < self.node_id, i.e. this machine is the successor

    #     if self.predecessor.id < self.id:
    #         if self.predecessor.id < target_hash <= self.id:
    #             return self.address
    #     elif self.predecessor.id > self.id:
    #         if target_hash > self.predecessor.id or target_hash <= self.id:
    #             return self.address

    #     previous_key = self.finger_table[0][1]
    #     for i, (key, _) in enumerate(self.finger_table, start=1):
    #         if previous_key < key:
    #             if previous_key < target_hash <= key:
    #                 return self.finger_table[i - 1][1]

    #         if target_hash > previous_key or target_hash < key:
    #             return self.finger_table[i - 1][1]

    #         previous_key = key

    #     return self.finger_table[-1][1]

    def find_successor(self, target_hash):
        target_hash %= ID_SPACE_SIZE
        current = self
        visited = set()

        while True:
            current_marker = id(current)
            if current_marker in visited:
                raise RuntimeError("Successor lookup encountered a routing cycle")
            visited.add(current_marker)

            if target_hash == current.id:
                return current

            successor = current.successor
            if successor is current:
                return current

            if current._in_open_closed_interval(target_hash, current.id, successor.id):
                return successor

            next_hop = current.closest_preceding_node(target_hash)
            if next_hop is current or id(next_hop) in visited:
                next_hop = successor
            current = next_hop

    def closest_preceding_node(self, target_hash):
        target_hash %= ID_SPACE_SIZE
        target_distance = (target_hash - self.id) % ID_SPACE_SIZE
        best_distance = 0
        best_node = self

        for node_id, node in self.finger_table:
            distance = (node_id - self.id) % ID_SPACE_SIZE
            if 0 < distance < target_distance and distance > best_distance:
                best_distance = distance
                best_node = node

        return best_node

    @staticmethod
    def _in_open_closed_interval(value, start, end):
        if start < end:
            return start < value <= end
        if start > end:
            return value > start or value <= end
        return True

    def join(self, bootstrap_node):
        if not bootstrap_node:
            return
        return

    def update_fingers():
        return

    def get_new_data():
        return

    def remove():
        return

    def put_file(file_hash, file_ip):
        return

    def get_file(file_hash):
        return
