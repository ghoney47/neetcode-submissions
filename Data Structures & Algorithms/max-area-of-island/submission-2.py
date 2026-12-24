class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0

     

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                

                if grid[i][j] == 0:
                    continue

                # run BFS on that plot
                temp = 1
                dq = deque([(i, j)])
                grid[i][j] = 0

                while len(dq) > 0:
                    r, c = dq.popleft()
                    up = (r, c + 1)
                    down = (r, c - 1)
                    left = (r - 1, c)
                    right = (r + 1, c)

                    coords = [up, down, left, right]

                    for y, x in coords:
                        if x >= 0 and x < len(grid[i]) and y >= 0 and y < len(grid) and grid[y][x] == 1:
                            grid[y][x] = 0
                            dq.append((y, x))
                            temp += 1
                
                if temp > res: res = temp
            

        return res
                    
                    
