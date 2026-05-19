"""
Hinger Project
Coursework 001 for: CMP-6058A Artificial Intelligence

Implements the Agent class for Task 3

@author: B21 (100429584, 100437178, 100428101)
@date:   20/10/2025
"""

import copy
from a1_state import State

class Agent:
    #3a initialiser
    def __init__(self, size, name="b21"):
        self.modes = ["minimax", "alphabeta"]
        self.name = name
        self.size = size

    #3b __str__ method
    def __str__(self):
        return f"agent is {self.name}\nPlaying on a {self.size[0]} by {self.size[1]} grid"

    #3c move method
    def move(self, state, mode="minimax"):
        if mode == "minimax":
            return self.minimax(state)
        elif mode == "alphabeta":
            return "alphabeta"
        else:
            return "This mode doesn't exist"

    #3d Mini max
    def minimax(self, state):
        best_value = float('-inf')
        best_move = None

        for move in state.get_moves():
            s = state.move(move)

            if s.numHingers() > 0:
                return move


            value = self.min_value(s)
            if value > best_value:
                best_value = value
                best_move = move

        return best_move

    def min_value(self, state):
        if state.numHingers() != 0:
            return -1

        moves = list(state.get_moves())
        if not moves:
            return 0

        value = float('inf')
        for move in moves:
            s = state.move(move)
            value = min(value, self.max_value(s))
        return value

    def max_value(self, state):
        if state.numHingers() != 0:
            return 1

        moves = list(state.get_moves())
        if not moves:
            return 0

        value = float('-inf')
        for move in moves:
            s = state.move(move)
            value = max(value, self.min_value(s))
        return value
    
    #3d Alphabeta
    def evaluate(self, state):
        rating = 0

        cell_count = state.active_cell_count()
        region_count = state.numRegions()

        rating -= (cell_count * 10) + (region_count * 100)

        print(rating)

        return rating

    def alphabeta(self, state, depth=2, alpha = float("-inf"), beta = float("inf"), maximising = True):
        print(alpha, beta)
        current_moves = state.moves()

        if state.active_cell_count() == 0:
            return 0

        if depth == 0:
            return self.evaluate(state) #ugh

        if maximising:
            value = float("-inf")

            for next_state in current_moves:
                if next_state.isHinger():
                    return float("inf") #Win
                
                value = max(value, self.alphabeta(next_state, depth - 1, alpha, beta, False))
                alpha = max(alpha, value)

                if value >= beta:
                    break

            return value
        else:
            value = float("inf")

            for next_state in current_moves:
                if next_state.isHinger():
                    return float("-inf") #Loss
                
                value = min(value, self.alphabeta(next_state, depth - 1, alpha, beta, True))
                beta = min(beta, value)

                if value <= alpha:
                    break

            return value

    #3f Monte Carlos research on geeks for geeks UNFINISHED
    class MCTSNode:
        def __init__(self, state, parent = None, action = None):
            self.state = state
            self.parent = parent
            self.action = action
            self.children = []
            self.visits = 0
            self.wins = 0
            self.untried_actions = self.get_actions()
            self.player = 1
    #3g UNFINISHED
    def win(self, state):
        return

#3e
def tester():
    grid = [[1,1,1],
            [1,1,1],
            [1,1,1]]
    agent = Agent((3,3))
    state= State(grid)
    print(state)
    print(state.numHingers())
    print(agent.alphabeta(state))

if __name__ == "__main__":
    tester()