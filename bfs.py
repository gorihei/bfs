from collections import deque
from collections.abc import Callable

class Node:

    def __init__(self, data):
        self.data = data
        self.nexts: list[Node] = []

    def add(self, next_node: Node):
        self.nexts.append(next_node)

node1 = Node("a")

node1.add(Node("b"))
node1.add(Node("c"))
node1.add(Node("d"))

node1.nexts[0].add(Node("e"))
node1.nexts[0].nexts[0].add(Node("k"))
node1.nexts[0].add(Node("f"))

node1.nexts[1].add(Node("h"))
node1.nexts[1].nexts[0].add(Node("g"))

node1.nexts[2].add(Node("i"))
node1.nexts[2].add(Node("j"))
node1.nexts[2].nexts[0].add(Node("l"))


def bfs_find(self, target, *, key: Callable[["Node"], object] = lambda n: n.data):
    queue = deque([self])
    visited: set[int] = set()

    while queue:
        node = queue.popleft()
        node_id = id(node)
        if node_id in visited:
            continue
        visited.add(node_id)

        # 探索中の要素を出力
        print(f"visiting: {key(node)!r}")

        if key(node) == target:
            return node

        for child in node.nexts:
            queue.append(child)

    return None


Node.bfs_find = bfs_find

# 使い方例
found = node1.bfs_find("g")
print(found.data if found else None)