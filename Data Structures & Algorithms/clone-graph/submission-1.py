"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if not node:
            return None
        res = root = Node(node.val)
        visited = {}
        def dfs(original_node, copy_node):
            visited[original_node] = copy_node
            for neighbor in original_node.neighbors:
                if neighbor not in visited:
                    new_copy = Node(val=neighbor.val)
                    copy_node.neighbors.append(new_copy)
                    dfs(neighbor, new_copy)
                else:
                    copy_node.neighbors.append(visited[neighbor])
        
        dfs(node, root)
        return res