class Solution:
    def solve(self, board: List[List[str]]) -> None:
        canreach = set()


        m, n = len(board), len(board[0])

        directions = [[0,1],[0,-1],[1,0],[-1,0]]

        def dfs(i, j):
            canreach.add((i, j))
            for direction in directions:
                ni, nj = i + direction[0], j + direction[1]
                if ni < 0 or ni >= m or nj < 0 or nj >= n or board[ni][nj] == 'X' or (ni, nj) in canreach:
                    continue
                dfs(ni, nj)
        
        for i in range(m):
            if board[i][0] == 'O':
                dfs(i, 0)
            if board[i][n-1] == 'O':
                dfs(i, n-1)
        
        for i in range(n):
            if board[0][i] == 'O':
                dfs(0, i)
            if board[m-1][i] == 'O':
                dfs(m-1, i)
        
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O' and (i, j) not in canreach:
                    board[i][j] = 'X'
            
                                
