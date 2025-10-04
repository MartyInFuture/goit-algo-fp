class Node:
    def __init__(self, value: int, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self):
        self.head: Node | None = None

    def append(self, value: int) -> None:
        n = Node(value)
        if not self.head:
            self.head = n
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = n

    def print_list(self) -> None:
        cur = self.head
        vals = []
        while cur:
            vals.append(str(cur.value))
            cur = cur.next
        print(" -> ".join(vals) if vals else "∅")

def reverse(head: Node | None) -> Node | None:
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def insertion_sort(head: Node | None) -> Node | None:
    sorted_head = None
    cur = head
    while cur:
        nxt = cur.next
        if not sorted_head or cur.value <= sorted_head.value:
            cur.next = sorted_head
            sorted_head = cur
        else:
            p = sorted_head
            while p.next and p.next.value < cur.value:
                p = p.next
            cur.next = p.next
            p.next = cur
        cur = nxt
    return sorted_head


def merge_sorted(a: Node | None, b: Node | None) -> Node | None:
    dummy = Node(0)
    tail = dummy
    pa, pb = a, b
    while pa and pb:
        if pa.value <= pb.value:
            tail.next = pa
            pa = pa.next
        else:
            tail.next = pb
            pb = pb.next
        tail = tail.next
    tail.next = pa if pa else pb
    return dummy.next


if __name__ == "__main__":
    ll = LinkedList()
    for v in [4, 1, 3, 2, 2, -1]:
        ll.append(v)
    print("оригінал:")
    ll.print_list()

    ll.head = reverse(ll.head)
    print("після reverse:")
    ll.print_list()

    ll.head = insertion_sort(ll.head)
    print("після insertion_sort:")
    ll.print_list()

    a = LinkedList();  [a.append(x) for x in [1, 4, 6]]
    b = LinkedList();  [b.append(x) for x in [0, 2, 3, 7]]
    merged_head = merge_sorted(a.head, b.head)
    merged = LinkedList(); merged.head = merged_head
    print("merge_sorted(a, b):")
    merged.print_list()