import tkinter as tk
from gui.colors import WALL, START, TARGET, FRONTIER, EXPLORED, PATH, EMPTY

# Color mapping for Tkinter
COLOR_MAP = {
    WALL: "red",
    EMPTY: "white",
    START: "green",
    TARGET: "blue",
    FRONTIER: "cyan",
    EXPLORED: "yellow",
    PATH: "purple"
}

def draw_grid_tk(canvas, grid, cell_size, numbers=None):
    canvas.delete("all")
    rows = len(grid)
    cols = len(grid[0])
    
    for r in range(rows):
        for c in range(cols):
            x1, y1 = c * cell_size, r * cell_size
            x2, y2 = x1 + cell_size, y1 + cell_size
            
            color = COLOR_MAP.get(grid[r][c], "white")
            canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")
            
            # Draw visit numbers if they exist
            if numbers and numbers[r][c] != 0:
                canvas.create_text(x1 + cell_size/2, y1 + cell_size/2, 
                                   text=str(numbers[r][c]), fill="black", font=("Arial", 10, "bold"))
    canvas.update()