class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = defaultdict(list)

        for node1, node2 in edges:
            graph[node1].append(node2)
            graph[node2].append(node1)

        visited = set()
        q = deque([(0, -1)])  # (node, parent)

        while q:
            curr, parent = q.popleft()

            if curr in visited:
                return False

            visited.add(curr)

            for node in graph[curr]:
                if node == parent:
                    continue

                q.append((node, curr))

        return len(visited) == n