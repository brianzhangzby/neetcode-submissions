class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = []
        for i in range(n):
            board.append(['.'] * n)

        def canplace(x, y):
            # horizontal
            for i in range(n):
                if i != y and board[x][i] == 'Q':
                    return False
            # vertical
            for i in range(n):
                if i != x and board[i][y] == 'Q':
                    return False
            
            # diagonal
            directions = [(1,1), (1,-1), (-1,1), (-1,-1)]
            for dx, dy in directions:
                tempx, tempy = x, y
                # print(tempx+dx)
                while 0 <= tempx + dx < n and 0 <= tempy + dy < n:
                    if board[tempx+dx][tempy+dy] == 'Q':
                        return False
                    tempx += dx
                    tempy += dy
            
            return True

        res = []
        
        
        def backtrack(row):
            if row == n:
                tmp = []
                for line in board:
                    tmp.append(''.join(line))
                res.append(tmp)
                return

            for i in range(n):
                if canplace(row, i):
                    board[row][i] = 'Q'
                    backtrack(row+1)
                    board[row][i] = '.'
        
        backtrack(0)
        return res


