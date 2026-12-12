class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        visited = set()
        q = deque()
        m, n = len(grid), len(grid[0])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i,j))
                    visited.add((i,j))
        
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        distance = 1
        while q:
            for i in range(len(q)):
                x, y = q.popleft()
                for direction in directions:
                    dx, dy = direction
                    newx = x + dx
                    newy = y + dy
                    print(newx, newy)
                    if newx < 0 or newx >= m or newy < 0 or newy >= n or (newx, newy) in visited or grid[newx][newy] == -1:
                        continue
                    visited.add((newx,newy))
                    if grid[newx][newy] == 2147483647:
                        grid[newx][newy] = distance


                    q.append((newx, newy))
            distance += 1
                    

