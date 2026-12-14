from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        directions = [(-1,0), (0,-1), (1,0), (0,1)]
        visited = set()
        fresh = set()
        maximum = 0
        queue = deque()
        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == 2:
                    queue.append(((x,y),1))
                elif grid[x][y] == 1:
                    fresh.add((x,y))
        while queue:
            (x1,y1),lvl = queue.popleft()
            for x2,y2 in directions:
                x,y = x1+x2,y1+y2
                if (x,y) not in visited and x >=0 and x <len(grid) and y>=0 and y<len(grid[0]) and grid[x][y] == 1:
                    fresh.remove((x,y))
                    visited.add((x,y))
                    queue.append(((x,y),lvl+1))
                    maximum = max(lvl,maximum)
        
        return maximum if len(fresh) == 0 else -1
            




        
