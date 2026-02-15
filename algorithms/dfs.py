import time
from utils.movement import MOVEMENTS
from gui.colors import FRONTIER, EXPLORED, PATH, START, TARGET
from gui.visualizer import draw_grid_tk

def dfs(grid, start, target, canvas):
    rows, cols = len(grid), len(grid[0])
    # Tracking the visit order for the yellow nodes
    numbers_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    visit_counter = 0
    
    # DFS uses a Stack
    stack = [start]
    visited = {start}
    parent = {}

    while stack:
        current = stack.pop()
        row, col = current

        # Mark as EXPLORED (Yellow) and update the GUI
        if current != start and current != target:
            grid[row][col] = EXPLORED
            visit_counter += 1
            numbers_grid[row][col] = visit_counter
        
        # Immediate visualization for the animation effect
        draw_grid_tk(canvas, grid, 40, numbers_grid)
        time.sleep(0.05) # Control the animation flow

        if current == target:
            reconstruct_path_tk(grid, numbers_grid, parent, start, target, canvas)
            return True

        # To keep the STRICT CLOCKWISE order in a Stack, we reverse the list 
        # so 'Up' ends up on top of the stack and is popped first
        for move in reversed(MOVEMENTS):
            new_row, new_col = row + move[0], col + move[1]

            if is_valid(grid, new_row, new_col):
                if (new_row, new_col) not in visited:
                    visited.add((new_row, new_col))
                    parent[(new_row, new_col)] = current

                    # Mark as FRONTIER (Cyan)
                    if (new_row, new_col) != target:
                        grid[new_row][new_col] = FRONTIER
                    
                    stack.append((new_row, new_col))
                    # Refresh visualization to show the newly added frontier nodes
                    draw_grid_tk(canvas, grid, 40, numbers_grid)

    return False

def is_valid(grid, row, col):
    rows, cols = len(grid), len(grid[0])
    return 0 <= row < rows and 0 <= col < cols and grid[row][col] != -1

def reconstruct_path_tk(grid, numbers, parent, start, target, canvas):
    current = target
    while current in parent:
        current = parent[current]
        if current == start:
            break
        r, c = current
        grid[r][c] = PATH # Purple final path
        draw_grid_tk(canvas, grid, 40, numbers)
        time.sleep(0.05)