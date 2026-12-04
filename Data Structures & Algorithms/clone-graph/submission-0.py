
#Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        else:

            old_new = {}
            start = node
            stk = [start]
            seen = set()
            seen.add(start)

            while stk:
                node = stk.pop()
                old_new[node] = Node(val=node.val)

                for neigh_node in node.neighbors:
                    if neigh_node not in seen:
                        seen.add(neigh_node)
                        stk.append(neigh_node)
                    
            for u,v in old_new.items():
                for neigh in u.neighbors:
                    v.neighbors.append(old_new[neigh])

        return old_new[start]



        