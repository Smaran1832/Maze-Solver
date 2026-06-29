from pyamaze import maze,agent,textLabel,COLOR
from collections import deque
from timeit import timeit


#maze structure
#   cell  ,E,W,N,S
# "(1, 1)",1,0,0,0
# "(2, 1)",1,0,0,1
# "(3, 1)",1,0,1,0
# "(4, 1)",1,0,0,1
# "(5, 1)",1,0,1,1

#BFS is sure to find the shortest path due to its FIFO implmentation
def BFS(m,start=None):
    if start is None:
        start=(m.rows,m.cols)
    frontier = deque()       #list to track the last visited nodes whose neighbours are still not explored
    frontier.append(start)
    bfsPath = {}
    explored = [start]      #list to track the discovered nodes (maintain the order of exploration among the nodes)
    bSearch=[]

    while len(frontier)>0:      #only false when no path exists to goal  
        currCell=frontier.popleft()
        #if reached goal exit loop
        if currCell==m._goal:
            break
        #check if paths in order EAST SOUTH NORTH WEST are blocked (i.e walls represented by 1)
        for d in 'ESNW':
            if m.maze_map[currCell][d]==True:
                if d=='E':
                    childCell=(currCell[0],currCell[1]+1)
                elif d=='W':
                    childCell=(currCell[0],currCell[1]-1)
                elif d=='S':
                    childCell=(currCell[0]+1,currCell[1])
                elif d=='N':
                    childCell=(currCell[0]-1,currCell[1])
                if childCell in explored:
                    continue
                frontier.append(childCell)
                explored.append(childCell)
                bfsPath[childCell] = currCell
                bSearch.append(childCell)
    
    #backtracking only the solution path from goal to start      
    fwdPath={}
    cell=m._goal
    while cell!=(m.rows,m.cols):
        fwdPath[bfsPath[cell]]=cell
        cell=bfsPath[cell]
    return bSearch,bfsPath,fwdPath

if __name__=='__main__':
    m=maze(10,10)
    # m.CreateMaze(1,1,theme=COLOR.light)
    m.CreateMaze(1,1,theme=COLOR.light,loopPercent=100)

    dSeacrh,dfsPath,fwdPath=BFS(m)

    #Length of the Solution Path
    textLabel(m,'BFS Path Length',len(fwdPath)+1)
    #Length of all the cells needed to be traversed
    textLabel(m,'BFS Path Traversed Length',len(dSeacrh)+1)
    
    Explorer=agent(m,footprints=True,filled=True,color=COLOR.green)
    Bactracker=agent(m,1,1,goal=(m.rows,m.cols),footprints=True,color=COLOR.cyan)
    Final_Solution=agent(m,footprints=True,shape="arrow",color=COLOR.light)
    m.tracePath({Explorer:dSeacrh},showMarked=True)
    m.tracePath({Bactracker:dfsPath})
    m.tracePath({Final_Solution:fwdPath})

    # Average time per 1000 executions
    t1=timeit(stmt='BFS(m)',number=1000,globals=globals())
    textLabel(m,'BFS Time',t1)

    m.run()