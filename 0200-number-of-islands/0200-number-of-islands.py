from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        x_len = len(grid)
        y_len = len(grid[0])
        number = 0
        visited = set()
        directions = [(0,1), (1,0), (-1,0), (0,-1)]

        def count(start_x,start_y):
            queue = deque()
            queue.append((start_x,start_y))
            while queue:
                x1,y1 = queue.popleft()
                for x,y in directions:
                    x2,y2 = x1+x,y1+y
                    if (x2,y2) not in visited and x2<x_len and x2>=0 and y2<y_len and y2>=0 and grid[x1+x][y1+y] == "1":
                        visited.add((x2,y2))
                        queue.append((x2,y2))

        for x in range(x_len):
            for y in range(y_len):
                if(x,y) not in visited:
                    val = grid[x][y]
                    if val == "1":
                        count(x,y)
                        number+=1
        
        return number