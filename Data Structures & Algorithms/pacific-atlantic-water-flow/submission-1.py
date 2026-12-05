from collections import deque
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row,col = len(heights),len(heights[0])

        p_seen = set()
        p_queue = deque()

        a_seen = set()
        a_queue = deque()

        for i in range(col):
            p_seen.add((0,i))
            p_queue.append((0,i))

        for j in range(1,row):
            p_seen.add((j,0))    
            p_queue.append((j,0))

        for i in range(row):
            a_seen.add((i,col-1))    
            a_queue.append((i,col-1))

        for j in range(col-1):
            a_seen.add((row-1,j))
            a_queue.append((row-1,j)) 

        def flow(queue,seen):
            
            while queue:
                r,c = queue.popleft()
                
                direc = [(0,1),(1,0),(-1,0),(0,-1)]
                for lef,rig in direc:
                    ri,ci = r+lef,c+rig
                    if 0 <= ri < row and 0 <= ci < col and heights[ri][ci] >= heights[r][c] and (ri,ci) not in seen:
                        seen.add((ri,ci))
                        queue.append((ri,ci))
            return seen          

        p_seen = flow(p_queue,p_seen)
        a_seen = flow(a_queue,a_seen)

        return list(p_seen.intersection(a_seen))               











