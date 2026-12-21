"""
Merging Waste-Collection Routes  (CO3 | L4 | SDG 11)
Two wards keep their stops as sorted singly linked lists (sorted by distance
from the depot). We merge them into one route in place and can reverse it.
"""


class Node:
    """A waste-collection stop."""
    __slots__ = ("distance", "next")

    def __init__(self, distance):
        self.distance = distance   # distance from depot (km)
        self.next = None


def build_list(values):
    """Helper: build a linked list from a Python list."""
    head = tail = None
    for v in values:
        node = Node(v)
        if head is None:
            head = tail = node
        else:
            tail.next = node
            tail = node
    return head


def to_list(head):
    """Helper: linked list -> Python list (for printing/testing)."""
    out = []
    while head:
        out.append(head.distance)
        head = head.next
    return out


# ---------------- (a) Merge two sorted lists, no new nodes ----------------
def merge_routes(a, b):
    """Merge sorted lists a and b by relinking existing nodes only."""
    if a is None:
        return b
    if b is None:
        return a

    # pick the head (smaller first stop); <= keeps the merge stable
    if a.distance <= b.distance:
        head, a = a, a.next
    else:
        head, b = b, b.next
    tail = head

    while a and b:
        if a.distance <= b.distance:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next

    tail.next = a if a else b      # attach the leftover tail in O(1)
    return head


# ---------------- (b) Reverse the combined list (return trip) -------------
def reverse_route(head):
    """Reverse the list in place by flipping next pointers."""
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev, curr = curr, nxt
    return prev


# ------------------------------- Demo / tests ------------------------------
if __name__ == "__main__":
    ward1 = build_list([1.2, 3.5, 5.0, 8.4])
    ward2 = build_list([0.8, 2.1, 5.0, 9.7, 12.0])
    print("Ward 1        :", to_list(ward1))
    print("Ward 2        :", to_list(ward2))

    combined = merge_routes(ward1, ward2)
    print("Combined route:", to_list(combined))

    returning = reverse_route(combined)
    print("Return trip   :", to_list(returning))

    # edge cases
    assert to_list(merge_routes(None, None)) == []
    assert to_list(merge_routes(build_list([1, 2]), None)) == [1, 2]
    assert to_list(merge_routes(None, build_list([3]))) == [3]
    assert to_list(reverse_route(None)) == []
    assert to_list(reverse_route(build_list([7]))) == [7]
    assert to_list(merge_routes(build_list([1, 2, 3]), build_list([4, 5]))) == [1, 2, 3, 4, 5]
    print("All tests passed.")
