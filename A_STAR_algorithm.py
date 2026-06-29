from pyamaze import maze,agent,COLOR,textLabel
from queue import PriorityQueue
from math import sqrt
from timeit import timeit


def h(cell1, cell2):    #heuristic function calculation (estimate cost)
    x1, y1 = cell1
    x2, y2 = cell2
    # return sqrt((x1-x2)**2+(y1-y2)**2)  #euclidean
    # return ((x1-x2)**2+(y1-y2)**2)          #euclidean equivalent for lower computation
    return (abs(x1 - x2) + abs(y1 - y2))  #manhattan
    
def AStar(m,start=None):
    if start is None:
        start=(m.rows,m.cols)
    open = PriorityQueue()
    open.put((h(start, m._goal), h(start, m._goal), start))
    aPath = {}
    g_score = {row: float("inf") for row in m.grid}    #actual cost for moving
    g_score[start] = 0
    f_score = {row: float("inf") for row in m.grid}    #estimate cost to reach goal
    f_score[start] = h(start, m._goal)
    searchPath=[start]
    while not open.empty():
        currCell = open.get()[2]
        searchPath.append(currCell)
        if currCell == m._goal:
            break        
        for d in 'ESNW':
            if m.maze_map[currCell][d]==True:
                if d=='E':
                    childCell=(currCell[0],currCell[1]+1)
                elif d=='W':
                    childCell=(currCell[0],currCell[1]-1)
                elif d=='N':
                    childCell=(currCell[0]-1,currCell[1])
                elif d=='S':
                    childCell=(currCell[0]+1,currCell[1])

                temp_g_score = g_score[currCell] + 1
                temp_f_score = temp_g_score + h(childCell, m._goal)

                if temp_f_score < f_score[childCell]:   
                    aPath[childCell] = currCell
                    g_score[childCell] = temp_g_score
                    f_score[childCell] = temp_g_score + h(childCell, m._goal)
                    open.put((f_score[childCell], h(childCell, m._goal), childCell))

    #backtracking only the solution path from goal to start                      
    fwdPath={}
    cell=m._goal
    while cell!=start:
        fwdPath[aPath[cell]]=cell
        cell=aPath[cell]
    return searchPath,aPath,fwdPath

if __name__=='__main__':
    m=maze(10,10)
    # m.CreateMaze(1,1,theme=COLOR.light)
    m.CreateMaze(1,1,theme=COLOR.light,loopPercent=100)
    

    searchPath,aPath,fwdPath=AStar(m)
    Explorer=agent(m,footprints=True,filled=True,color=COLOR.green)
    Bactracker=agent(m,1,1,goal=(m.rows,m.cols),footprints=True,color=COLOR.cyan)
    Final_Solution=agent(m,footprints=True,shape="arrow",color=COLOR.light)

    m.tracePath({Explorer:searchPath},delay=300)
    m.tracePath({Bactracker:aPath},delay=300)
    m.tracePath({Final_Solution:fwdPath},delay=300)

    #Length of the Solution Path
    l=textLabel(m,'A Star Path Length',len(fwdPath)+1)
    #Length of all the cells needed to be traversed
    l=textLabel(m,'A Star Search Length',len(searchPath))
    # Average time per 1000 executions
    t1=timeit(stmt='AStar(m)',number=1000,globals=globals())
    textLabel(m,'A Star Time',t1)

    m.run()
