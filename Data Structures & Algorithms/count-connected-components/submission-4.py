class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = {}
        for edge in edges:
            if edge[0] not in graph:
                graph[edge[0]] = [edge[1]]
            else:
                graph[edge[0]].append(edge[1])
            
            if edge[1] not in graph:
                graph[edge[1]] = [edge[0]]
            else:
                graph[edge[1]].append(edge[0])
        
        res = 0
        visited = set()
        
        def traverse(node):
            nonlocal res
            
            if node in visited:
                return
            q = deque()
            q.append(node)
            visited.add(node)
            res += 1
            while q:
                curr = q.popleft()
                for neighbour in graph.get(curr, []):
                    if neighbour not in visited:
                        visited.add(neighbour)
                        q.append(neighbour)

        for node in range(n):
            traverse(node)
        
        return res
    