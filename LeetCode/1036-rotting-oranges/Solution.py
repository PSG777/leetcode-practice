from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        queue = deque()
        freshOranges = 0
        minutes = 0
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    freshOranges += 1

                if grid[row][col] == 2:
                    queue.append((row, col, minutes))

        while queue:
            r, c, minutes = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    grid[nr][nc] == 1):

                    freshOranges -= 1
                    grid[nr][nc] = 2
                    queue.append((nr, nc, minutes + 1))

        if freshOranges == 0:
            return minutes

        return -1