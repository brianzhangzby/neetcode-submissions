class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # init
        graph = defaultdict(list)
        degrees = [0] * numCourses

        # construct graph
        for course, pre in prerequisites:
            graph[pre].append(course)
            degrees[course] += 1
        
        # initialise q
        q = deque()
        for course in range(numCourses):
            if degrees[course] == 0:
                q.append(course)
        
        completed = 0
        while q:
            curr = q.popleft()
            completed += 1

            for course in graph[curr]:
                degrees[course] -= 1

                if degrees[course] == 0:
                    q.append(course)

        return completed == numCourses


        