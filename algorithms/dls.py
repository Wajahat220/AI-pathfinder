import time
from utils.movement import MOVEMENTS
from gui.colors import FRONTIER, EXPLORED, PATH, START, TARGET
from gui.visualizer import draw_grid_tk

def dls(grid, start, target, canvas, limit, numbers_grid=None, visit_counter=0):
    rows, cols = len(grid), len(grid[0])
    if numbers_grid is None:
        numbers_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    # Stack stores (node, current_depth)
    stack = [(start, 0)]
    visited = {start: 0} # Tracks the minimum depth found for each node
    parent = {}

    while stack:
        current, depth = stack.pop()
        row, col = current

        if current == target:
            reconstruct_path_tk(grid, numbers_grid, parent, start, target, canvas)
            return True, visit_counter

        # Only expand if we haven't hit the depth limit
        if depth < limit:
            if current != start and current != target:
                grid[row][col] = EXPLORED
                visit_counter += 1
                numbers_grid[row][col] = visit_counter
            
            draw_grid_tk(canvas, grid, 40, numbers_grid)
            time.sleep(0.05) # Visualizing the process

            # Reversed movements to maintain strict clockwise order in a Stack
            for move in reversed(MOVEMENTS):
                nr, nc = row + move[0], col + move[1]
                
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != -1:
                    if (nr, nc) not in visited or visited[(nr, nc)] > depth + 1:
                        visited[(nr, nc)] = depth + 1
                        parent[(nr, nc)] = current
                        if (nr, nc) != target: grid[nr][nc] = FRONTIER
                        stack.append(((nr, nc), depth + 1))
    
    return False, visit_counter

def reconstruct_path_tk(grid, numbers, parent, start, target, canvas):
    curr = target
    while curr in parent:
        curr = parent[curr]
        if curr == start: break
        grid[curr[0]][curr[1]] = PATH # Purple path highlight
        draw_grid_tk(canvas, grid, 40, numbers)
        time.sleep(0.05)