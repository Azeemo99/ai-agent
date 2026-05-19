"""
Hinger Project
Coursework 001 for: CMP-6058A Artificial Intelligence

Includes a State class for Task 1

@author: B21 (100429584, 100437178, 100428101)
@date:   04/10/2025

"""

directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1),
            (-1, -1),
            (-1, 1),
            (1, -1),
            (1, 1),
        ]

import copy
class State:
    #1a
    def __init__(self, grid):
        self.grid = grid

    #1b
    def __str__(self):
        str = ""
        for y in self.grid:
            s = ""
            for x in y:
                s = f"{s}{x} "
            s = s + "\n"
            str = str + s

        return str

    #1c
    def moves(self):
        count = 0
        for y in range(len(self.grid)):

            for x in range(len(self.grid[0])):
                if self.grid[y][x] != 0:
                    grid = copy.deepcopy(self.grid)
                    grid[y][x] = grid[y][x] -1
                    yield State(grid)
                    count+=1

        if count == 0:
            return False

    #1d
    def numRegions(self):
        count = 0
        visited = set()

        for y in range(len(self.grid)):
            for x in range(len(self.grid[0])):
                if self.grid[y][x] != 0 and (y, x) not in visited:
                    self.findRegion_r(y, x, visited)
                    count += 1
        return count

    def findRegion_r(self, y, x, visited):
        if (y, x) in visited:
            return
        if not (0 <= y < len(self.grid)) or not (0 <= x < len(self.grid[0])):
            return
        if self.grid[y][x] == 0:
            return

        visited.add((y, x))

        for dy, dx in directions:
            self.findRegion_r(y + dy, x + dx, visited)

    #1e
    def numHingers(self):
        count = 0
        for y in range(len(self.grid)):
            for x in range(len(self.grid[0])):
                if self.grid[y][x] != 0:

                    s = copy.deepcopy(self.grid)
                    s = State(s)
                    s.grid[y][x] = self.grid[y][x] - 1
                    region_dif = self.numRegions() - s.numRegions()
                    if region_dif < 0:
                        count += 1

        return count

    #1f additional utility methods

    def clone(self):
        s =[row[:] for row in self.grid]
        new_state = State(s)
        return new_state
    
    def getGridSize(self):
        return len(self.grid[0]), len(self.grid)


    def getActiveAdjacentCells(self, x, y):
        cells = []

        lx, ly = self.getGridSize()

        for dy, dx in directions:
            nx, ny = x + dx, y + dy

            if nx < 0 or ny < 0 or nx >= lx or ny >= ly:
                continue

            if self.grid[ny][nx] > 0:
                cells.append((nx, ny))

        return cells

    def getMoveCost(self, x, y):
        return 1 + len(self.getActiveAdjacentCells(x, y))
    
    def isHinger(self, next_state):
        return next_state.numRegions() > self.numRegions()

        
        return False
        
    #extra methods here

    def __eq__(self, other):
        return self.grid == other.grid

    def get_moves(self):
        count = 0
        for y in range(len(self.grid)):

            for x in range(len(self.grid[0])):
                if self.grid[y][x] != 0:
                    grid = copy.deepcopy(self.grid)
                    grid[y][x] = grid[y][x] -1
                    t = (x, y)
                    yield t
                    count+=1

        if count == 0:
            return False

    def move(self, pos):
        s = copy.deepcopy(self)
        s.grid[pos[1]][pos[0]] = s.grid[pos[1]][pos[0]] -1
        return s

    def active_cell_count(self):
        count = 0
        for y in range(len(self.grid)):

            for x in range(len(self.grid[0])):
                if self.grid[y][x] != 0:
                    count+=1
        return count
#1g
def tester():
    #testing the String representation.
    state1 = [[1,1,0,0,2],[1,1,0,0,0],[0,0,1,1,1],[0,0,0,1,1]]
    sa = State(state1)
    print("String representation test:")
    print(sa)

    #testing moves function
    print("\nmoves function test:")
    for move in sa.moves():
        print(move)

    #testing numRegions function
    print("numRegions function test:")
    print(sa.numRegions())

    #testing numHingers function
    print("numHingers function test:")
    print(sa.numHingers())



if __name__ == "__main__":
    state1 = [[1, 1, 0, 0, 2], [1, 1, 0, 0, 0], [0, 0, 1, 1, 1], [0, 0, 0, 1, 1]]
    state = State(state1)
    print(state)
    print(state.numHingers())
    #tester()