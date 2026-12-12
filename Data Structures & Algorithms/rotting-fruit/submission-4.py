class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        q = deque()
        freshcount = 0
        time = 0
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                elif grid[i][j] == 1:
                    freshcount += 1
        if freshcount == 0:
            return 0
        
        while q:
            for i in range(len(q)):
                curr = q.popleft()

                for direction in directions:
                    newx, newy = curr[0] + direction[0], curr[1] + direction[1]
                    if newx < 0 or newx >= m or newy < 0 or newy >= n:
                        continue
                    
                    if grid[newx][newy] == 1:
                        grid[newx][newy] = 2
                        freshcount -= 1
                        q.append((newx, newy))
            time += 1
            if freshcount == 0:
                return time
        
        return -1
                



        
        