import time
from algorithms.dls import dls

def iddfs(grid, start, target, canvas):
    rows, cols = len(grid), len(grid[0])
    max_depth = rows * cols # Absolute limit to prevent infinite loops
    
    visit_counter = 0
    numbers_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for depth in range(max_depth):
        # Reset visual markers (FRONTIER/EXPLORED) for the new iteration
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] in [4, 5]: grid[r][c] = 0
        
        # Run DLS for the current depth
        found, visit_counter = dls(grid, start, target, canvas, depth, numbers_grid, visit_counter)
        
        if found:
            return True
            
    return False