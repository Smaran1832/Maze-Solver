from pyamaze import maze, agent,COLOR, textLabel
from timeit import timeit

def value_iteration(m, discount_factor=0.99, theta=0.0001):
    states = [(i, j) for i in range(1, m.rows+1) for j in range(1, m.cols+1)]
    V = {s: 0 for s in states}          #Value function initializing the to 0 for all states
    policy = {s: 'E' for s in states}   #seting East(arbitiary decision) as the policy all states initially

    def one_step_lookahead(state, V):   #expected utility of each possible action from a given state
        actions = 'ESNW'
        rewards = -1            #rewards for moving a steps is set to -1 to promote shortest path
        Q = {}
        #for all possible directions
        for action in actions:
            #if not a wall
            if m.maze_map[state][action]:
                if action == 'E':
                    next_state = (state[0], state[1]+1)
                elif action == 'W':
                    next_state = (state[0], state[1]-1)
                elif action == 'S':
                    next_state = (state[0]+1, state[1])
                elif action == 'N':
                    next_state = (state[0]-1, state[1])
                Q[action] = rewards + discount_factor * V[next_state]   #factoring in the immediate reward and the discounted value of the next state.
            else:
                Q[action] = float('-inf') # Impossible action
        return Q

    iteration_count=0
    while True:
        delta = 0
        iteration_count += 1   #incrementing the number of iterations 
        for state in states:
            #goal state
            if state == (1,1): # will remain 0 slowly propogating its effect to its the neighbours since all other cell will have negative values
                continue
            #best case based on returned q value
            best_action_value = max(one_step_lookahead(state, V).values())    
            delta = max(delta, abs(V[state] - best_action_value))
            V[state] = best_action_value
        if delta < theta:       
            break

    for state in policy:
        if state == (1,1): #if goal state skip 
            continue
        policy[state] = max(one_step_lookahead(state, V), key=one_step_lookahead(state, V).get)

    return policy, iteration_count


if __name__ == '__main__':
    m = maze(5,5)
    # m.CreateMaze(1,1,theme=COLOR.light)
    m.CreateMaze(1,1,theme=COLOR.light,loopPercent=100)
    optimal_policy, iteration_count = value_iteration(m)

    print(optimal_policy)
    
    print(f"Value iteration converged after {iteration_count} iterations.")

    Final_Solution = agent(m, footprints=True, shape='arrow',color=COLOR.cyan)           

    # Convert the policy into a path
    current_cell = (m.rows, m.cols)
    path = {}
    while current_cell != (1,1):
        action = optimal_policy[current_cell]
        if action == 'E':
            next_cell = (current_cell[0], current_cell[1]+1)
        elif action == 'W':
            next_cell = (current_cell[0], current_cell[1]-1)
        elif action == 'S':
            next_cell = (current_cell[0]+1, current_cell[1])
        elif action == 'N':
            next_cell = (current_cell[0]-1, current_cell[1])
        path[current_cell] = next_cell
        current_cell = next_cell
    

    #Number of iterations
    l=textLabel(m,'Number of iterations',iteration_count)
    t1=timeit(stmt='value_iteration(m)',number=100,globals=globals())
    textLabel(m,'MDP Value iteration Time',t1)

    m.tracePath({Final_Solution:path})
    m.run()

