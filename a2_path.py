"""
Hinger Project
Coursework 001 for: CMP-6058A Artificial Intelligence

Includes a State class for Task 1

@author: B21 (100429584, 100437178, 100428101)
@date:   04/10/2025

"""
from a1_state import State
import heapq

import copy
import time
t = time.time()
#2a
def path_BFS(start, end):
    queue = [(start, [start])]
    while queue:
        vertex, path = queue.pop(0)
        if vertex.numHingers() != 0:
            continue
        adj = [u for u in vertex.moves() if u not in path]
        for v in adj:
            if v.numHingers() != 0:
                queue.append((v, path+[v]))
            elif v.__eq__(end):
                return path + [v]

            else:
                queue.append((v, path + [v]))
    return None

#2b
def path_DFS(start, end):
    stack = [(start, [start])]
    while stack:
        vertex, path = stack.pop()
        if vertex.numHingers() != 0:
            continue
        adj = [u for u in vertex.moves() if u not in path]
        for v in adj:
            if v.numHingers() != 0:
                stack.append((v, path+[v]))
            elif v.__eq__(end):
                return path + [v]

            else:
                stack.append((v, path + [v]))
    return None
#2c
def path_IDDFS(start, end, max_depth=50):
    for limit in range(max_depth):
        path = DLS(start, end, limit)
        if path is not None:
            return path
    return None
'''
Depth Limited Search used by the path_IDDFS method. This method calls its self on each 
of the start states child nodes, reducing the limit by one ensuring it does not explore
any nodes past the limit level.
'''

def DLS(start, end, limit, path=None):
    if path is None:
        path = [start]

    if start.numHingers() != 0:
        return None

    if start == end:
        return path

    if limit <= 0:
        return None

    for v in start.moves():
        if v not in path:
            result = DLS(v, end, limit-1, path + [v])
            if result is not None:
                return result

    # If no child returned a solution
    return None

#2d
'''
Heuristics function gets the total amount of counters per cell then mutliplies it by
the cost to remove the counter but halved, this is to prevent the heuristics from 
vastly overestimating the total cost to remove the remaining cells.
'''
def path_astar(start_state, end_state):
    def heuristic(current_state, goal_state):
        moves_cost = 0 #estimated cost to reach end state
        grid_size = current_state.getGridSize()

        for y in range(grid_size[1]):
            for x in range(grid_size[0]):
                if current_state.grid[y][x] > goal_state.grid[y][x]:
                    moves_cost += (current_state.grid[y][x] - goal_state.grid[y][x]) * (current_state.getMoveCost(x, y) / 2)
                    #amount of counters needed to remove in cell multiplied by cost to remove counter divided by 2 as to not overestimate

        return moves_cost
    
    if start_state.numHingers() > 0 or end_state.numHingers() > 0: #no safe path if either of these are hingers
        return None
    
    state_set = []
    count = 0 #using this to keep priority when 2 f costs are the same
    visited_states = {}
    visited_states[str(start_state)] = 0
    start_h_cost = heuristic(start_state, end_state)
    
    heapq.heappush(state_set, (start_h_cost, count, 0, start_state, []))

    while state_set:
        _, _, g_cost, current_state, safe_path = heapq.heappop(state_set)

        str_current = str(current_state)

        if str_current in visited_states and visited_states[str_current] < g_cost:
            continue #better path already found so skip

        if current_state.grid == end_state.grid:
            return safe_path #reached final state so return safe path
        
        possible_cells = []
        lx, ly = current_state.getGridSize()

        for y in range(0, ly):
            for x in range(0, lx):
                if current_state.grid[y][x] > end_state.grid[y][x]:
                    possible_cells.append((x, y))

        for cell in possible_cells:
            next_state = current_state.move(cell)
            str_next = str(next_state)

            if next_state.numHingers() > 0:
                continue #not a safe path to take so skip

            new_g_cost = g_cost + current_state.getMoveCost(cell[0], cell[1])

            if not (str_next in visited_states) or new_g_cost < visited_states[str_next]: #next state of path chosen
                visited_states[str_next] = new_g_cost

                new_h_cost = heuristic(next_state, end_state)
                new_f_cost = new_g_cost + new_h_cost
                new_path = safe_path + [next_state]

                count += 1

                heapq.heappush(state_set, (new_f_cost, count, new_g_cost, next_state, new_path))
    
    return None #no safe path found

#2e
def tester():
    #path_astar testing
    test_grid1 = [
        [1, 1, 1, 0],
        [1, 1, 1, 1],
        [1, 2, 1, 1],
        [0, 0, 1, 1]
    ]

    test_grid2 = [
        [0, 0, 0, 0],
        [0, 0, 1, 1],
        [0, 1, 1, 1],
        [0, 0, 0, 0]
    ]

    test_state1 = State(test_grid1)
    test_state2 = State(test_grid2)

    if result := path_astar(test_state1, test_state2):
        for state in result:
            print(str(state))
            
    tests = [
        ([[1,1],[1,1]], [[0,0],[0,0]], True),
        ([[0, 1, 0], [1, 1, 1], [0, 0, 0]], [[0, 0, 0], [0, 0, 0], [0, 0, 0]],True),
        ([[1, 1, 1, 1]], [[0, 0, 0, 0]],False),
        ([[1,1,1],[1,0,1],[1,1,1]], [[0,0,0],[0,0,0],[0,0,0]],False)
    ]
    s = tests[0][0]
    S = State(s)
    e = tests[0][1]
    E = State(e)

    for i in path_DFS(S, E):
        print(i)

    compare()





    return

#2f
def compare():

    tests = [
        ([[1, 1], [1, 1]], [[0, 0], [0, 0]], True),
        ([[0, 1, 0], [1, 1, 1], [0, 0, 0]], [[0, 0, 0], [0, 0, 0], [0, 0, 0]], True),
        ([[1, 1, 1, 1]], [[0, 0, 0, 0]], False),
        ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], [[0, 0, 0], [0, 0, 0], [0, 0, 0]], False)
    ]

    algorithms = [
        (path_BFS, "BFS"), (path_DFS, "DFS"), (path_IDDFS, "IDDFS"), (path_astar, "A*")
    ]

    count = 1;
    for i in tests:
        print(f"Test {count}")
        count+=1
        s = State(i[0])
        e = State(i[1])
        for alg in algorithms:
            t= 0
            correct = 0
            l = 0;
            for n in range(0,3):
                start = time.perf_counter()
                res = alg[0](s,e)
                if res is None and not i[2] :
                    correct +=1
                elif i[2]:
                    correct +=1
                    l +=len(res)
                end = time.perf_counter()
                t+= end - start
            print(f"{alg[1]}, {correct}/3 correct, {t* 1000/3} ms average, {l/3} length average.")

    return

#2g UNFINISHED
def min_safe(start, end):
    if len(start) != len(end):
        return False
    if len(start[0] != len(end[0])):
        return False

if __name__ == "__main__":
    compare()
