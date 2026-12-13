class Solution:
    def exist(self, board, word):
        m, n = len(board), len(board[0])
        directions = [[0,1], [0,-1], [1,0], [-1,0]]
        visited = set()
        res = False

        def backtrack(index, x, y):
            nonlocal res

            if board[x][y] != word[index]:
                return

            if index == len(word) - 1:
                res = True
                return

            visited.add((x, y))

            for dx, dy in directions:
                newx = x + dx
                newy = y + dy

                if newx < 0 or newx >= m or newy < 0 or newy >= n:
                    continue

                if (newx, newy) in visited:
                    continue

                backtrack(index + 1, newx, newy)

            visited.remove((x, y))

        for i in range(m):
            for j in range(n):
                backtrack(0, i, j)
                if res:
                    return True

        return False