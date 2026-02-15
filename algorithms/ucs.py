import heapq
import time
from utils.movement import MOVEMENTS
from gui.colors import FRONTIER, EXPLORED, PATH, START, TARGET
from gui.visualizer import draw_grid_tk

def ucs(grid, start, target, canvas):
    rows, cols = len(grid), len(grid[0])
    numbers_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    visit_counter = 0
    
    # Priority Queue stores (cost, (row, col))
    pq = [(0, start)]
    visited = {start: 0}
    parent = {}

    while pq:
        cost, current = heapq.heappop(pq)
        row, col = current

        if current == target:
            reconstruct_path_tk(grid, numbers_grid, parent, start, target, canvas)
            return True

        if current != start and current != target:
            grid[row][col] = EXPLORED
            visit_counter += 1
            numbers_grid[row][col] = visit_counter
        
        draw_grid_tk(canvas, grid, 40, numbers_grid)
        time.sleep(0.05)

        for move in MOVEMENTS:
            new_row, new_col = row + move[0], col + move[1]
            new_cost = cost + 1 # Each step has a static cost of 1

            if is_valid(grid, new_row, new_col):
                if (new_row, new_col) not in visited or new_cost < visited[(new_row, new_col)]:
                    visited[(new_row, new_col)] = new_cost
                    parent[(new_row, new_col)] = current
                    
                    if (new_row, new_col) != target:
                        grid[new_row][new_col] = FRONTIER
                    
                    heapq.heappush(pq, (new_cost, (new_row, new_col)))
    return False

def is_valid(grid, row, col):
    rows, cols = len(grid), len(grid[0])
    return 0 <= row < rows and 0 <= col < cols and grid[row][col] != -1

def reconstruct_path_tk(grid, numbers, parent, start, target, canvas):
    current = target
    while current in parent:
        current = parent[current]
        if current == start: break
        grid[current[0]][current[1]] = PATH
        draw_grid_tk(canvas, grid, 40, numbers)
        time.sleep(0.05)