from pyamaze import maze,agent,textLabel,COLOR
from timeit import timeit

#maze structure
#   cell  ,E,W,N,S
# "(1, 1)",1,0,0,0
# "(2, 1)",1,0,0,1
# "(3, 1)",1,0,1,0
# "(4, 1)",1,0,0,1
# "(5, 1)",1,0,1,1

#DFS is not sure to find the shortest path (varies with the exploration order and the goal state)
def DFS(m,start=None):
    if start is None:
        start=(m.rows,m.cols)
    explored=[start]    #list to track the discovered nodes (maintain the order of exploration among the nodes)
    frontier=[start]    #list to track the last visited nodes that are not fully explored
    dfsPath={}  #dictionary to track the exact steps per step
    dSeacrh=[]  #list to mark the order of the visisted cells
    while len(frontier)>0:  #only false when no path exists to goal  
        currCell=frontier.pop()
        dSeacrh.append(currCell)
        #if reached goal exit loop
        if currCell==m._goal:
            break
        
        
        poss=0 
        #check if paths in order EAST SOUTH NORTH WEST are blocked (i.e walls represented by 1)
        for d in 'ESNW':
            if m.maze_map[currCell][d]==True:
                if d =='E':
                    child=(currCell[0],currCell[1]+1)
                if d =='W':
                    child=(currCell[0],currCell[1]-1)
                if d =='N':
                    child=(currCell[0]-1,currCell[1])
                if d =='S':
                    child=(currCell[0]+1,currCell[1])
                if child in explored:
                    continue
                poss+=1
                explored.append(child)
                frontier.append(child)
                dfsPath[child]=currCell
        #if there are more than 1 possibility mark the cell to trace bactracking in visualization         
        if poss>1:
            m.markCells.append(currCell)

    #backtracking only the solution path from goal to start        
    fwdPath={}
    cell=m._goal
    while cell!=start:
        fwdPath[dfsPath[cell]]=cell
        cell=dfsPath[cell]
    return dSeacrh,dfsPath,fwdPath

if __name__=='__main__':
    m=maze(10,10)
    m.CreateMaze(1,1,theme=COLOR.light)
    # m.CreateMaze(1,1,theme=COLOR.light,loopPercent=100)

    dSeacrh,dfsPath,fwdPath=DFS(m)

    #Length of the Solution Path
    textLabel(m,'DFS Path Length',len(fwdPath)+1)
    #Length of all the cells needed to be traversed
    textLabel(m,'DFS Path Traversed Length',len(dSeacrh)+1)
    
    Explorer=agent(m,footprints=True,filled=True,color=COLOR.green)
    Bactracker=agent(m,1,1,goal=(m.rows,m.cols),footprints=True,color=COLOR.cyan)
    Final_Solution=agent(m,footprints=True,shape="arrow",color=COLOR.light)
    m.tracePath({Explorer:dSeacrh},showMarked=True)
    m.tracePath({Bactracker:dfsPath})
    m.tracePath({Final_Solution:fwdPath})

    # Average time per 1000 executions
    t1=timeit(stmt='DFS(m)',number=1000,globals=globals())
    textLabel(m,'DFS Time',t1)

    m.run()