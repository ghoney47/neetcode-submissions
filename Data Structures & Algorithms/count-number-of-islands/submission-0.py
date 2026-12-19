class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #bfs on the grid
        num_islands = 0
        visited = [[False] * len(grid[0]) for _ in range(len(grid))]

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1" and not visited[i][j]:
                    num_islands += 1
                    # run bfs
                    visited[i][j] = True
                    dq = deque([(i, j)])
                    while len(dq) > 0:
                        (r, c) = dq.popleft()
                        # add those up or down
                        up = (r + 1, c)
                        down = (r - 1, c)
                        left = (r, c - 1)
                        right = (r, c + 1)

                        positions = [up, down, left, right]

                        for (y, x) in positions:
                            if y >= 0 and y < len(grid) and x >= 0 and x < len(grid[i]):
                                if grid[y][x] == "1" and not visited[y][x]:
                                    dq.append((y, x))
                                    visited[y][x] = True

        return num_islands



