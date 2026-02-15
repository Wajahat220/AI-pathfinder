from collections import deque
import time
from utils.movement import MOVEMENTS
from gui.colors import FRONTIER, EXPLORED, PATH, START, TARGET
from gui.visualizer import draw_grid_tk

def bidirectional(grid, start, target, canvas):
    rows, cols = len(grid), len(grid[0])
    numbers_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    v_count = 0

    # Two queues for BFS from both ends
    q_start = deque([start])
    q_target = deque([target])
    
    vis_start = {start: None} # Node: Parent
    vis_target = {target: None}

    while q_start and q_target:
        # Expand one level from Start side
        res = expand(q_start, vis_start, vis_target, grid, canvas, numbers_grid)
        if res: return reconstruct_bidir(grid, vis_start, vis_target, res, canvas)
        
        # Expand one level from Target side
        res = expand(q_target, vis_target, vis_start, grid, canvas, numbers_grid)
        if res: return reconstruct_bidir(grid, vis_start, vis_target, res, canvas)
        
    return False

def expand(queue, my_vis, other_vis, grid, canvas, numbers):
    curr = queue.popleft()
    r, c = curr
    
    for move in MOVEMENTS:
        nr, nc = r + move[0], c + move[1]
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] != -1:
            if (nr, nc) in other_vis: # Intersection found!
                my_vis[(nr, nc)] = curr
                return (nr, nc)
            if (nr, nc) not in my_vis:
                my_vis[(nr, nc)] = curr
                if grid[nr][nc] not in [START, TARGET]: grid[nr][nc] = EXPLORED
                draw_grid_tk(canvas, grid, 40, numbers)
                time.sleep(0.02)
                queue.append((nr, nc))
    return None

def reconstruct_bidir(grid, vis_s, vis_t, meeting_point, canvas):
    # Trace back to Start
    curr = meeting_point
    while curr:
        if grid[curr[0]][curr[1]] not in [START, TARGET]: grid[curr[0]][curr[1]] = PATH
        curr = vis_s.get(curr)
        draw_grid_tk(canvas, grid, 40)
    # Trace back to Target
    curr = vis_t.get(meeting_point)
    while curr:
        if grid[curr[0]][curr[1]] not in [START, TARGET]: grid[curr[0]][curr[1]] = PATH
        curr = vis_t.get(curr)
        draw_grid_tk(canvas, grid, 40)
    return True