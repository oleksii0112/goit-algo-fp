class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        if not self.head:
            self.head = Node(data)
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = Node(data)
    
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("Попереднього вузла не існує.")
            return
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    def search_element(self, data) -> Node | None:
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None

    def delete_node(self, key: int):
        cur = self.head
        if cur and cur.data == key:
            self.head = cur.next
            cur = None
            return
        prev = None
        while cur and cur.data != key:
            prev = cur
            cur = cur.next
        if cur is None:
            return
        prev.next = cur.next
        cur = None

    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def lists_merge(self, l1, l2):
        fake_head = Node()
        current = fake_head
        while l1 and l2:
            if l1.data <= l2.data:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next
        if l1:
            current.next = l1
        else:
            current.next = l2
        return fake_head.next
    
    def merge_sort(self, head):
        if not head or not head.next:
            return head
        by_one_node = head
        by_two_nodes = head.next
        while by_two_nodes and by_two_nodes.next:
            by_one_node = by_one_node.next
            by_two_nodes = by_two_nodes.next.next
        mid = by_one_node.next
        by_one_node.next = None
        left = self.merge_sort(head)
        right = self.merge_sort(mid)
        return self.lists_merge(left, right)


if __name__ == '__main__':

    first_list = LinkedList()
    first_list.insert_at_beginning(5)
    first_list.insert_at_beginning(10)
    first_list.insert_at_beginning(15)
    first_list.insert_at_end(20)
    first_list.insert_at_end(25)
    print("Зв'язний список 1: ")
    first_list.print_list()

    first_list.reverse()
    print("Зв'язний список 1 після реверсування :")
    first_list.print_list()

    second_list = LinkedList()
    second_list.insert_at_beginning(59)
    second_list.insert_at_beginning(20)
    second_list.insert_at_beginning(35)
    print("Зв'язний список 2: ")
    second_list.print_list()

    second_list.reverse()
    print("Зв'язний список 2 після реверсування :")
    second_list.print_list()

    first_list.head = first_list.merge_sort(first_list.head)
    print("Зв'язний список 1 відсортовано:")
    first_list.print_list()
    second_list.head = second_list.merge_sort(second_list.head)
    print("Зв'язний список 2 відсортовано:")
    second_list.print_list()

    merged_head = first_list.lists_merge(first_list.head, second_list.head)
    merged_list = LinkedList()
    merged_list.head = merged_head

    print("Об'єднаний відсортований список:")
    merged_list.print_list()