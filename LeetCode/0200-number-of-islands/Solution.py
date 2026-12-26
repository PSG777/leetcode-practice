class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        stack = []
        visited = set()
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        islands = 0
        rows = len(grid)
        cols = len(grid[0])

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1" and (row, col) not in visited:
                    stack.append((row, col))
                    visited.add((row, col))
                    islands += 1

                    while stack:
                        r, c = stack.pop()

                        for dr, dc in directions:
                            nr, nc = r + dr, c + dc

                            if (0 <= nr < rows and
                                0 <= nc < cols and
                                grid[nr][nc] == "1" and
                                (nr, nc) not in visited):

                                stack.append((nr, nc))
                                visited.add((nr, nc))

        return islands