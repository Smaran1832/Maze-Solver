from pyamaze import maze, agent, COLOR, textLabel
from timeit import timeit

def policy_iteration(m, discount_factor=0.99, theta=0.0001):
    states = [(i, j) for i in range(1, m.rows+1) for j in range(1, m.cols+1)]
    V = {s: 0 for s in states}         #Value function initializing the to 0 for all states
    policy = {s: 'N' for s in states}  # Initializing the policy to a North(arbitiary policy) for all states
    num_evaluations = 0
    num_improvements = 0
    def one_step_lookahead(state, V):       #expected utility of each possible action from a given state
        actions = 'NSEW'
        rewards = -1                 #rewards for moving a steps is set to -1 to promote shortest path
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
                Q[action] = rewards + discount_factor * V.get(next_state, 0)    #factoring in the immediate reward and the discounted value of the next state.
            else:
                Q[action] = float('-inf') # Impossible action
        return Q

    def policy_eval(policy, V):
        nonlocal num_evaluations
        while True:
            num_evaluations+=1 #incrementing the number of evaluations
            delta = 0
            for state in states:
                if state == (1, 1):  # Assuming (1, 1) is the goal state
                    continue
                v = V[state]
                action = policy[state]
                rewards = -1  # Assuming a constant reward for all actions
                if action == 'E' and m.maze_map[state][action]:
                    next_state = (state[0], state[1]+1)
                elif action == 'W' and m.maze_map[state][action]:
                    next_state = (state[0], state[1]-1)
                elif action == 'S' and m.maze_map[state][action]:
                    next_state = (state[0]+1, state[1])
                elif action == 'N' and m.maze_map[state][action]:
                    next_state = (state[0]-1, state[1])
                else:
                    next_state = state
                V[state] = rewards + discount_factor * V.get(next_state, 0)
                delta = max(delta, abs(v - V[state]))
            if delta < theta:
                break

    def policy_improvement(V):
        nonlocal num_improvements
        policy_stable = True
        for state in states:
            if state == (1, 1):  # Assuming (1, 1) is the goal state
                continue
            old_action = policy[state]
            Q = one_step_lookahead(state, V)
            best_action = max(Q, key=Q.get)
            policy[state] = best_action
            if old_action != best_action:
                policy_stable = False
                num_improvements+=1  #incrementing the number of improvements 
        return policy_stable

    while True:
        policy_eval(policy, V)  #With the updated policy, re-evaluate V.
        if policy_improvement(V):
            break

    return policy,num_evaluations,num_improvements

if __name__ == '__main__':
    m = maze(10,10)
    # m.CreateMaze(1,1,theme=COLOR.light)
    m.CreateMaze(1,1,theme=COLOR.light,loopPercent=100)

    optimal_policy,num_evaluations,num_improvements = policy_iteration(m)

    Final_Solution = agent(m, footprints=True, shape='arrow')

    # Convert the policy into a path
    current_cell = (m.rows, m.cols)
    path = {}
    while current_cell != (1,1):
        action = optimal_policy.get(current_cell)
        if action is None:
            print(f"No action available from cell {current_cell}, stopping path construction.")
            break
        if action == 'E':
            next_cell = (current_cell[0], current_cell[1]+1)
        elif action == 'W':
            next_cell = (current_cell[0], current_cell[1]-1)
        elif action == 'S':
            next_cell = (current_cell[0]+1, current_cell[1])
        elif action == 'N':
            next_cell = (current_cell[0]-1, current_cell[1])
        else:
            print(f"Invalid action '{action}' from cell {current_cell}, stopping path construction.")
            break

        path[current_cell] = next_cell
        current_cell = next_cell
        if current_cell == (1, 1):
            path[current_cell] = None
            break

    #Total number of evaluations
    l=textLabel(m,'Number of policy evaluations',num_evaluations)
     #Total number of improvements
    l=textLabel(m,'Number of policy improvements',num_improvements)        
    t1=timeit(stmt='policy_iteration(m)',number=100,globals=globals())
    textLabel(m,'Policy iteration Time',t1)    

    print('Path constructed:', path)
    m.tracePath({Final_Solution:path})
    m.run()


