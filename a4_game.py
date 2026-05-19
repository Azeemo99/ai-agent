"""
Hinger Project
Coursework 001 for: CMP-6058A Artificial Intelligence

Implements the gameplay loop for Task 4

@author: B21 (100429584, 100437178, 100428101)
@date:   28/10/2025
"""

import time
import copy
from a1_state import State
from a3_agent import Agent

ENABLE_TIMER = True           
TURN_TIME_LIMIT = 60          
SAVE_HISTORY = True           
HISTORY_FILENAME = "game_history.txt"
SHOW_SUMMARY = True           


def _is_valid_move(state, move):
    if not isinstance(move, tuple) or len(move) != 2:
        return False
    x, y = move
    if not isinstance(x, int) or not isinstance(y, int):
        return False

    lx, ly = state.getGridSize()  
    if x < 0 or y < 0 or x >= lx or y >= ly:
        return False

    if state.grid[y][x] <= 0:
        return False

    return True


def _get_human_move(state, player_tag="A"):
    try:
        s = input(f"Player {player_tag} (human) move 'x y': ").strip()
        parts = s.split()
        if len(parts) != 2:
            return None
        x = int(parts[0])
        y = int(parts[1])
        return (x, y)
    except Exception:
        return None


def _get_agent_move(agent, state):
    try:
        mv = agent.move(state)  
        if isinstance(mv, tuple) and len(mv) == 2:
            return mv
        
        mv = agent.minimax(state)
        return mv
    except Exception:
        return None


def play(state, agentA, agentB):
    nameA = (agentA.name if isinstance(agentA, Agent) and hasattr(agentA, "name") else "HumanA") if agentA is not None else "HumanA"
    nameB = (agentB.name if isinstance(agentB, Agent) and hasattr(agentB, "name") else "HumanB") if agentB is not None else "HumanB"

    total_time = {"A": 0.0, "B": 0.0}
    move_count = 0
    history = []  

    current = "A"  
    players = {"A": agentA, "B": agentB}
    names = {"A": nameA, "B": nameB}

    while True:
        print("\nCurrent state:")
        print(state)

       
        if state.active_cell_count() == 0:
            print("All counters removed — draw.")
            if SAVE_HISTORY:
                _save_history(history)
            if SHOW_SUMMARY:
                _print_summary(move_count, total_time, nameA, nameB)
            return None

       
        agent = players[current]
        turn_start = time.time()

        if agent is None:
            move = _get_human_move(state, current)
        else:
            move = _get_agent_move(agent, state)

        turn_end = time.time()
        elapsed = turn_end - turn_start
        total_time[current] += elapsed

       
        if ENABLE_TIMER and elapsed > TURN_TIME_LIMIT:
            
            other = "B" if current == "A" else "A"
            print(f"Player {current} ({names[current]}) exceeded the {TURN_TIME_LIMIT}s turn limit.")
            print(f"Winner: {names[other]}")
            if SAVE_HISTORY:
                _save_history(history)
            if SHOW_SUMMARY:
                _print_summary(move_count, total_time, nameA, nameB)
            return names[other]

        
        if not _is_valid_move(state, move):
            other = "B" if current == "A" else "A"
            print(f"Illegal move by Player {current} ({names[current]}): {move}")
            print(f"Winner: {names[other]}")
            if SAVE_HISTORY:
                _save_history(history)
            if SHOW_SUMMARY:
                _print_summary(move_count, total_time, nameA, nameB)
            return names[other]

       
        next_state = state.move(move)
        history.append((current, move))
        move_count += 1

        if state.isHinger(next_state):
            print(f"Player {current} ({names[current]}) acted on a hinger cell! Winning move.")
            if SAVE_HISTORY:
                _save_history(history)
            if SHOW_SUMMARY:
                _print_summary(move_count, total_time, nameA, nameB)
            return names[current]

        
        state = next_state
        current = "B" if current == "A" else "A"


def _save_history(history):
    try:
        with open(HISTORY_FILENAME, "w") as f:
            for tag, mv in history:
                f.write(f"{tag}: {mv}\n")
        print(f"History saved to {HISTORY_FILENAME}")
    except Exception:
        print("Could not save move history.")


def _print_summary(move_count, total_time, nameA, nameB):
    print("\n--- Game Summary ---")
    print(f"Total moves: {move_count}")
    print(f"{nameA} total time: {round(total_time['A'], 3)}s")
    print(f"{nameB} total time: {round(total_time['B'], 3)}s")


# 4a tester()
def tester():
    
    grid = [
        [1, 1, 0],
        [0, 2, 1],
        [1, 1, 0]
    ]
    state = State(copy.deepcopy(grid))
    size = state.getGridSize()  # (width, height)
    agentA = Agent(size, name="AgentA")
    agentB = Agent(size, name="AgentB")

    print("Starting tester() game: AgentA vs AgentB")
    winner = play(state, None, agentB)
    print(f"\nGame over. Winner: {winner}")


if __name__ == "__main__":
    tester()
