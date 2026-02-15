from collections import deque
import time
from utils.movement import MOVEMENTS
from gui.colors import FRONTIER, EXPLORED, PATH, START, TARGET
from gui.visualizer import draw_grid_tk

def bfs(grid, start, target, canvas):
    rows, cols = len(grid), len(grid[0])
    numbers_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    visit_counter = 0
    queue = deque([start])
    visited = {start}
    parent = {}

    while queue:
        current = queue.popleft()
        r, c = current

        # Mark as EXPLORED (Yellow) and update the GUI
        if current != start and current != target:
            grid[r][c] = EXPLORED
            visit_counter += 1
            numbers_grid[r][c] = visit_counter
        
        draw_grid_tk(canvas, grid, 40, numbers_grid)
        time.sleep(0.05) # Delay for animation

        if current == target:
            # TRIGGER PATH RECONSTRUCTION
            reconstruct_path_tk(grid, numbers_grid, parent, start, target, canvas)
            return True

        # Follow strict clockwise order including main diagonal
        for move in MOVEMENTS:
            nr, nc = r + move[0], c + move[1]
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != -1: # Avoid static walls
                if (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = current
                    
                    # Mark as FRONTIER (Cyan)
                    if (nr, nc) != target: 
                        grid[nr][nc] = FRONTIER
                    
                    queue.append((nr, nc))
    return False

def reconstruct_path_tk(grid, numbers, parent, start, target, canvas):
    """Traces back from Target to Start and highlights the final route."""
    current = target
    while current in parent:
        current = parent[current]
        
        # Stop before highlighting the Start node itself
        if current == start:
            break
            
        r, c = current
        grid[r][c] = PATH  # Highlight node in Purple
        
        # Update GUI to show the path forming step-by-step
        draw_grid_tk(canvas, grid, 40, numbers)
        time.sleep(0.05)