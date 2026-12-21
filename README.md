# Merging Waste-Collection Routes (CO3 | L4 | SDG 11)

Two wards store waste-collection stops as sorted singly linked lists (by distance from depot).
This project merges them into one route **in place**, and reverses it for the return trip.

## Run
    python route_merge.py

## Functions
- `merge_routes(a, b)` – merges two sorted lists by relinking existing nodes (no new nodes).
- `reverse_route(head)` – reverses a list in place using three pointers.

## Complexity
| Operation | Time | Extra space |
|---|---|---|
| merge_routes (m + n nodes) | O(m + n) | O(1) |
| reverse_route (k nodes) | O(k) | O(1) |

## Why reusing nodes saves memory
A copy-based merge allocates m + n new nodes (O(m+n) extra memory) plus allocation
and garbage-collection cost. Relinking `next` pointers allocates nothing: only a few
pointer variables are used, so extra space is O(1). The final route reuses the same
objects, which also keeps cache behaviour good and avoids duplicates.
