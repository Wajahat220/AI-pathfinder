import tkinter as tk
from tkinter import messagebox

# Import configurations and colors
from config import ROWS, COLS
from gui.colors import WALL, START, TARGET, EMPTY, FRONTIER, EXPLORED, PATH
from gui.visualizer import draw_grid_tk

# Import all 6 Uninformed Search algorithms
from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from algorithms.dls import dls
from algorithms.iddfs import iddfs
from algorithms.bidirectional import bidirectional

# --- Global Grid State ---
grid = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
start_pos = None
target_pos = None
current_mode = "START" 
CELL_SIZE = 40 

def handle_grid_click(event):
    """Handles mouse clicks on the canvas to place Start, Target, or Walls."""
    global start_pos, target_pos
    col = event.x // CELL_SIZE
    row = event.y // CELL_SIZE
    
    if 0 <= row < ROWS and 0 <= col < COLS:
        if current_mode == "START":
            if start_pos: grid[start_pos[0]][start_pos[1]] = EMPTY
            start_pos = (row, col)
            grid[row][col] = START
        elif current_mode == "TARGET":
            if target_pos: grid[target_pos[0]][target_pos[1]] = EMPTY
            target_pos = (row, col)
            grid[row][col] = TARGET
        elif current_mode == "WALL":
            if grid[row][col] == EMPTY: grid[row][col] = WALL
            elif grid[row][col] == WALL: grid[row][col] = EMPTY
        
        draw_grid_tk(canvas, grid, CELL_SIZE)

def set_interaction_mode(mode_name):
    global current_mode
    current_mode = mode_name
    status_label.config(text=f"Mode: Setting {mode_name}")

def clear_path_only():
    """Resets search visuals (yellow/cyan) but keeps walls, start, and target."""
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] in [FRONTIER, EXPLORED, PATH]:
                grid[r][c] = EMPTY
    draw_grid_tk(canvas, grid, CELL_SIZE)

def reset_entire_grid():
    global start_pos, target_pos
    for r in range(ROWS):
        for c in range(COLS):
            grid[r][c] = EMPTY
    start_pos = None
    target_pos = None
    draw_grid_tk(canvas, grid, CELL_SIZE)

def execute_search():
    """Maps the GUI selection to the correct algorithm implementation."""
    if not start_pos or not target_pos:
        messagebox.showwarning("Input Required", "Please set both Start and Target positions.")
        return
    
    clear_path_only()
    selected_algo = algo_selection.get()
    
    # Logic for all 6 mandatory algorithms
    if selected_algo == "BFS":
        bfs(grid, start_pos, target_pos, canvas)
    elif selected_algo == "DFS":
        dfs(grid, start_pos, target_pos, canvas)
    elif selected_algo == "UCS":
        ucs(grid, start_pos, target_pos, canvas)
    elif selected_algo == "DLS":
        # Using a default limit of 15 for Depth-Limited Search
        dls(grid, start_pos, target_pos, canvas, limit=15)
    elif selected_algo == "IDDFS":
        iddfs(grid, start_pos, target_pos, canvas)
    elif selected_algo == "Bidirectional":
        bidirectional(grid, start_pos, target_pos, canvas)

# --- GUI Setup ---
root = tk.Tk()
root.title("AI PathFinder") # Mandatory Title Change

sidebar = tk.Frame(root, width=200, bg="#2c3e50", padx=10, pady=10)
sidebar.pack(side="left", fill="y")

tk.Label(sidebar, text="GRID TOOLS", fg="white", bg="#2c3e50", font=("Arial", 11, "bold")).pack(pady=5)
tk.Button(sidebar, text="Set Start (Green)", command=lambda: set_interaction_mode("START")).pack(fill="x", pady=2)
tk.Button(sidebar, text="Set Target (Blue)", command=lambda: set_interaction_mode("TARGET")).pack(fill="x", pady=2)
tk.Button(sidebar, text="Draw Walls (Red)", command=lambda: set_interaction_mode("WALL")).pack(fill="x", pady=2)

tk.Label(sidebar, text="ALGORITHMS", fg="white", bg="#2c3e50", font=("Arial", 11, "bold")).pack(pady=(20, 5))
algo_selection = tk.StringVar(value="BFS")
# Menu containing all 6 mandatory algorithms
algo_options = ["BFS", "DFS", "UCS", "DLS", "IDDFS", "Bidirectional"]
algo_menu = tk.OptionMenu(sidebar, algo_selection, *algo_options)
algo_menu.pack(fill="x", pady=5)

tk.Button(sidebar, text="▶ START SEARCH", bg="#27ae60", fg="white", font=("Arial", 10, "bold"), command=execute_search).pack(fill="x", pady=20)
tk.Button(sidebar, text="Clear Path", command=clear_path_only).pack(fill="x", pady=2)
tk.Button(sidebar, text="Reset Grid", command=reset_entire_grid).pack(fill="x", pady=2)

status_label = tk.Label(sidebar, text="Mode: Setting START", bg="#2c3e50", fg="#ecf0f1", font=("Arial", 9, "italic"))
status_label.pack(side="bottom", pady=10)

canvas = tk.Canvas(root, width=COLS * CELL_SIZE, height=ROWS * CELL_SIZE, bg="white")
canvas.pack(side="right", padx=10, pady=10)
canvas.bind("<Button-1>", handle_grid_click)

draw_grid_tk(canvas, grid, CELL_SIZE)
root.mainloop()