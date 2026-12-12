class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        dirs = [(0,1), (0,-1), (1,0), (-1,0)]
        
        res = False

        visited = set()
        def backtrack(i, j, index):
            nonlocal res
            
            print(visited, index)
            if index == len(word):
                res = True
                return
            visited.add((i, j))

            for di, dj in dirs:
                ni, nj = i + di, j + dj
                
                if 0 <= ni < m and 0 <= nj < n and ((ni, nj) not in visited) and board[ni][nj] == word[index]:
                    
                    backtrack(ni, nj, index + 1)
                    # visited.remove((ni, nj))
                    print("visited after remove:", visited)
            visited.remove((i, j))

        
        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]:
                    print("first letter matched at", i, j)
                    backtrack(i, j, 1)
        
        return res



# [["C","A","A"],
# ["A","A","A"],
# ["B","C","D"]]
