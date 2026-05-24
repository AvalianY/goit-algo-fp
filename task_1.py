class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def print_list(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

    def reverse(self):
        previous = None
        current = self.head

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        self.head = previous

    def insertion_sort(self):
        sorted_head = None
        current = self.head

        while current:
            next_node = current.next
            sorted_head = self._insert_sorted(sorted_head, current)
            current = next_node

        self.head = sorted_head

    def _insert_sorted(self, sorted_head, new_node):
        if sorted_head is None or new_node.data < sorted_head.data:
            new_node.next = sorted_head
            return new_node

        current = sorted_head

        while current.next and current.next.data < new_node.data:
            current = current.next

        new_node.next = current.next
        current.next = new_node

        return sorted_head


def merge_sorted_lists(list1, list2):
    dummy = Node()
    current = dummy

    first = list1.head
    second = list2.head

    while first and second:
        if first.data <= second.data:
            current.next = first
            first = first.next
        else:
            current.next = second
            second = second.next

        current = current.next

    if first:
        current.next = first

    if second:
        current.next = second

    merged_list = LinkedList()
    merged_list.head = dummy.next

    return merged_list


#Test
linked_list = LinkedList()

for value in [3, 1, 4, 2, 5]:
    linked_list.insert_at_end(value)

print("Початковий список:")
linked_list.print_list()

linked_list.reverse()
print("Реверсований список:")
linked_list.print_list()

linked_list.insertion_sort()
print("Відсортований список:")
linked_list.print_list()

list1 = LinkedList()
list2 = LinkedList()

for value in [1, 3, 5]:
    list1.insert_at_end(value)

for value in [2, 4, 6]:
    list2.insert_at_end(value)

print("Перший відсортований список:")
list1.print_list()

print("Другий відсортований список:")
list2.print_list()

merged = merge_sorted_lists(list1, list2)

print("Об'єднаний відсортований список:")
merged.print_list()