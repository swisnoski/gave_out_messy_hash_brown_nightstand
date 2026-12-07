import hashlib

BITSPACE = 2**160
ID_SPACE_SIZE = 1 << 160


class Node:
    def __init__(self, address):
        self.address = address
        address_bytes = address.encode("utf-8") if isinstance(address, str) else address
        self.id = int.from_bytes(hashlib.sha1(address_bytes).digest(), "big")
        self.successor = self
        self.predecessor = None
        self.finger_table = [None] * 160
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

    def join(self, bootstrap_node=None):
        self.predecessor = None

        if bootstrap_node is None:
            self.predecessor = self
            self.successor = self
            self.finger_table = [(self.id, self)] * 160

        else:
            self.successor = bootstrap_node.find_successor(self.id)
            for finger_index in range(160):
                bitspace_interval = (self.id + 2**finger_index) % BITSPACE
                finger_node = bootstrap_node.find_successor(bitspace_interval)
                self.finger_table[finger_index] = (finger_node.id, finger_node)

            self.update_successor_predecessor()
            self.get_new_data()

            # update finger tables
            start = self.successor
            every_node = start
            while True:
                every_node.update_fingers()
                every_node = every_node.successor
                if every_node is start:
                    break

    def update_fingers(self):
        for finger_index in range(160):
            bitspace_interval = (self.id + 2**finger_index) % BITSPACE
            finger_node = self.find_successor(bitspace_interval)
            self.finger_table[finger_index] = (finger_node.id, finger_node)

    def get_new_data(self):
        if self.successor is self:
            return

        successor_data = {}

        if self.id < self.successor.id:
            # loop over all data successor holds
            for key, value in self.successor.data.items():
                if self.id < key <= self.successor.id:
                    successor_data[key] = value
                else:
                    self.data[key] = value

        else:
            for key, value in self.successor.data.items():
                if key > self.id or key <= self.successor.id:
                    successor_data[key] = value
                else:
                    self.data[key] = value

        self.successor.data = successor_data

    def update_successor_predecessor(self):
        if self.successor == self:
            return
        self.predecessor = self.successor.predecessor
        self.predecessor.successor = self
        self.successor.predecessor = self

    def remove(self):
        for key, value in self.data.items():
            self.successor.data[key] = value

        self.predecessor.successor = self.successor
        self.successor.predecessor = self.predecessor

        # update finger tables
        start = self.successor
        every_node = start
        while True:
            every_node.update_fingers()
            every_node = every_node.successor
            if every_node is start:
                break

    def put_file(file_hash, file_ip):
        return

    def get_file(file_hash):
        return


def main():
    test1 = Node("1.1.1.1")
    test2 = Node("2.2.2.2")
    test3 = Node("3.3.3.3")
    test4 = Node("4.4.4.4")
    test5 = Node("5.5.5.5")
    test6 = Node("6.6.6.6")
    test1.join()
    test2.join(test1)
    test3.join(test1)
    test4.join(test1)
    test5.join(test1)
    test6.join(test4)

    print(test1.successor.address)
    print(test2.successor.address)
    print(test3.successor.address)
    print("----------------------------------")
    for i in range(160):
        print(test4.finger_table[i][1].address)
        # print(test2.finger_table[i][1].address)
        # print(test3.finger_table[i][1].address)
        # print("------------------------------------------")
    test2.remove()
    for i in range(160):
            print(test4.finger_table[i][1].address)

if __name__ == "__main__":
    main()
