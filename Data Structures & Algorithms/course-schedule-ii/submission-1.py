class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        indegree = [0] * numCourses
        path = []
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1
        
        q = deque()
        completable = 0
        for course in range(numCourses):
            if indegree[course] == 0:
                q.append(course)
        
        while q:
            curr = q.popleft()
            completable += 1
            path.append(curr)
            for neighbor in graph[curr]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    q.append(neighbor)

        if completable == numCourses:
            return path
        
        return []