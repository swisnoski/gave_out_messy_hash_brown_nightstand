import hashlib

BITSPACE = 2**160

class Node():
    def __init__(self, address):
        self.address = address
        self.id = hashlib.sha1(address.encode())
        self.id_int = int(hashlib.sha1(address.encode()).hexdigest(), 16)
        self.successor = self
        self.predecessor = None
        self.finger_table = [None] * 160
        self.data = {}

    def find_successor():
        return

    def join(self, bootstrap_node=None):
        self.predecessor = None

        if bootstrap_node is None:
            self.successor = self
            self.finger_table = [self] * 160

        else:
            self.successor = bootstrap_node.find_successor(self.id_int)
            for finger_index in range(160):
                bitspace_interval = (self.id_int + 2**finger_index) % BITSPACE
                self.finger_table[finger_index] = bootstrap_node.find_successor(bitspace_interval)
            self.update_successor_predecessor()
            self.get_new_data()


    def update_fingers(self):
        for finger_index in range(160):
            bitspace_interval = (self.id_int + 2**finger_index) % BITSPACE
            self.finger_table[finger_index] = self.find_successor(bitspace_interval)


    def get_new_data(self):
        if self.successor is self:
            return

        successor_data = {}
        
        if self.id_int < self.successor.id_int:
            # loop over all data successor holds 
            for key, value in self.successor.data.items():
                if self.id_int < key <= self.successor.id_int:
                    successor_data[key] = value
                else:
                    self.data[key] = value

        else: 
            for key, value in self.successor.data.items():
                if key > self.id_int or key <= self.successor.id_int:
                    successor_data[key] = value
                else:
                    self.data[key] = value

        self.successor.data = successor_data

    def update_successor_predecessor(self):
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
            node = node.successor
            if node is start:
                break


    def put_file(file_hash, file_ip):
        return

    def get_file(file_hash):
        return
