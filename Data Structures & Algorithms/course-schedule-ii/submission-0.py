class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # preq: courses
        # degrees to check if we can take a course
        # start bfs by filling q with takable courses
        graph = defaultdict(list)
        degrees = [0] * numCourses

        for course, pre in prerequisites:
            graph[pre].append(course)
            degrees[course] += 1

        q = deque()

        for i in range(numCourses):
            if degrees[i] == 0:
                q.append(i)
        
        res = []
        while q:
            curr = q.popleft()
            res.append(curr)

            for course in graph[curr]:
                degrees[course] -= 1

                if degrees[course] == 0:
                    q.append(course)
        
        if len(res) == numCourses:
            return res
        return []
