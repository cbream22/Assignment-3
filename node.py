# Implement your Node class here
class Node:
    def __init__(self, data):
        self.value = data
        self.next = None

    def __repr__(self):
        return f"Node({self.data!r})"