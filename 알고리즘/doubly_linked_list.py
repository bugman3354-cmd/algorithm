class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_first(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    def insert_last(self, data):
        new_node = Node(data)

        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

    def insert_after(self, target, data):
        current = self.search(target)

        if current is None:
            return

        if current == self.tail:
            self.insert_last(data)
            return

        new_node = Node(data)

        new_node.prev = current
        new_node.next = current.next
        current.next.prev = new_node
        current.next = new_node

    def delete_first(self):
        if self.head is None:
            return

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
          
    def delete_last(self):
        if self.tail is None:
            return

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

    def delete(self, data):
        current = self.search(data)

        if current is None:
            return

        if current == self.head:
            self.delete_first()
        elif current == self.tail:
            self.delete_last()
        else:
            current.prev.next = current.next
            current.next.prev = current.prev

    def search(self, data):
        current = self.head

        while current is not None:
            if current.data == data:
                return current

            current = current.next

        return None

    def print_forward(self):
        current = self.head

        while current is not None:
            print(current.data, end=" ")
            current = current.next

        print()

    def print_backward(self):
        current = self.tail

        while current is not None:
            print(current.data, end=" ")
            current = current.prev

        print()


if __name__ == "__main__":
    L = DoublyLinkedList()

    L.insert_first(20)
    L.insert_first(10)
    L.insert_last(30)
    L.insert_last(40)

    print("Forward:")
    L.print_forward()

    print("Backward:")
    L.print_backward()

    L.insert_after(20, 25)

    print("After insert:")
    L.print_forward()

    L.delete_first()
    L.delete_last()
    L.delete(25)

    print("After delete:")
    L.print_forward()

    node = L.search(30)

    if node is not None:
        print("Found:", node.data)
    else:
        print("Not found")
