from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        q = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if (
                    ((r == 0 or r == ROWS - 1 or c == 0 or c == COLS - 1)) and 
                board[r][c] == "O"
                ):
                    q.append((r, c))
                    board[r][c] = "#"
                    while q:
                        cur_r, cur_c = q.popleft()
                        for dr, dc in directions:
                            nr = cur_r + dr
                            nc = cur_c + dc
                            if (0 <= nr < ROWS and 0 <= nc < COLS and board[nr][nc] == "O"):
                                board[nr][nc] = "#"
                                q.append((nr, nc))

        for r in range(ROWS):
            for c in range(COLS):
                board[r][c] = "O" if board[r][c] == "#" else "X"