import hashlib

class Node():
    def __init__(self, address):
        self.address = address
        self.node_id = hashlib.sha1(address)
        self.successor = self
        self.predecessor = None 
        self.finger_table = {}
        self.data = {}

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

    