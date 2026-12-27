from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])

        queue = deque()

        for r in range(rows):
            for c in range(cols):
                on_edge = r in (0, rows-1) or c in (0, cols-1)
                if on_edge and board[r][c] == "O":
                    board[r][c] = "S"
                    queue.append((r, c))

        while queue:
            r, c = queue.popleft()

            for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
                nr, nc = r + dr, c + dc
                if (0<=nr<rows and 0<=nc<cols and board[nr][nc]=="O"):
                    board[nr][nc] = "S"
                    queue.append((nr, nc))

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"

                elif board[r][c] == "S":
                    board[r][c] = "O"


        