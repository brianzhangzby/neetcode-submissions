class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        q = deque()
        visited = set()
        m, n = len(grid), len(grid[0])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    q.append((i,j))
                    visited.add((i, j))
        
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        
        res = 0
        while q and fresh > 0:
            res += 1
            for i in range(len(q)):
                curr = q.popleft()
                for dire in directions:
                    ci, cj = curr
                    newi, newj = ci + dire[0], cj + dire[1]
                    if newi < 0 or newi >= m or newj < 0 or newj >= n or (newi, newj) in visited:
                        continue
                    else:
                        if grid[newi][newj] == 1:
                            fresh -= 1
                            q.append((newi, newj))
                            visited.add((newi, newj))
                if not q:
                    break
        
        return -1 if fresh > 0 else res
        
                    



        

