"""Contain implementation of a linked list"""
class Node:
    def __init__(self, val):
        self.val = val
        self.__next = None

    @property
    def next(self):
        return self.__next

    @next.setter
    def next(self, ref):
        if isinstance(ref, Node) or ref is None:
            self.__next = ref
class linked_list:
    #Tailless
    #It is definitely possible to insert anywhere in the list by keeping a counter and traverse
    #So is deletion
    def __init__(self, first_node_val):
        self.head=Node(first_node_val)

    def add(self, val):
        cur=self.head
        while cur.next:
            cur=cur.next
        cur.next=Node(val)

    def add_left(self, val):
        prev_head=self.head
        self.head=Node(val)
        self.head.next=prev_head
def traverse_linked_list(list):
    cur=list.head
    while cur:
        print(cur.val)
        cur=cur.next
list1=linked_list(1)
list1.add(2)
list1.add(3)
list1.add_left(0)
traverse_linked_list(list1)