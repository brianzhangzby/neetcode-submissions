class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])
        pac = set()
        at = set()
        
        directions = [[0,1], [0,-1], [1,0],[-1,0]]
        def dfs(i, j, sets):
            sets.add((i,j))
            for direction in directions:
                ni, nj = i + direction[0], j + direction[1]
                if ni < 0 or ni >= m or nj < 0 or nj >= n or (ni, nj) in sets or heights[ni][nj] < heights[i][j]:
                    continue
                
                dfs(ni, nj, sets)

        for i in range(m):
            dfs(i, 0, at)

        for i in range(n):
            dfs(0, i, at)

        for i in range(m):
            dfs(i, n-1, pac)
        
        for i in range(n):
            dfs(m-1, i, pac)

        inter = pac & at
        return [[i,j] for (i,j) in inter]


            

