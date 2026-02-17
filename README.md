# AI PathFinder - Uninformed Search Visualizer

An educational tool designed to visualize how different "blind" search strategies navigate a grid environment. This project demonstrates the step-by-step "thought process" of six fundamental AI algorithms as they attempt to find a path from a Start Point (S) to a Target Point (T) while navigating around static obstacles.

## 🚀 Features

- **Interactive GUI:** Built with Python's Tkinter, allowing users to dynamically set Start points, Target points, and draw custom static walls.
- **Real-time Visualization:** - **Frontier Nodes:** Blue/Cyan cells representing nodes in the queue/stack waiting to be explored.
    - **Explored Nodes:** Yellow cells marked with a "Visit Order" number to show exactly which nodes were checked and in what sequence.
    - **Final Path:** A distinct Purple highlight showing the final route discovered.
- **Six Search Strategies:**
    1. **Breadth-First Search (BFS):** Guaranteed shortest path in unweighted grids.
    2. **Depth-First Search (DFS):** Explores deep branches, potentially finding non-optimal paths.
    3. **Uniform-Cost Search (UCS):** Expands based on path cost (step cost = 1).
    4. **Depth-Limited Search (DLS):** DFS with a maximum depth constraint.
    5. **Iterative Deepening DFS (IDDFS):** Combines DFS space efficiency with BFS optimality.
    6. **Bidirectional Search:** Simultaneously searches from both start and target to meet in the middle.

## 🧭 Strict Movement Order

To satisfy specific assignment constraints, all algorithms follow a strict **Clockwise** expansion order, including only the **Main Diagonal**:
1. **Up**
2. **Right**
3. **Bottom**
4. **Bottom-Right** (Main Diagonal)
5. **Left**
6. **Top-Left** (Main Diagonal)

*Note: Diagonals like Top-Right and Bottom-Left are explicitly ignored.*

## 📂 Project Structure

AI_A1_22F_XXXX/
├── main.py              # Entry point & Tkinter GUI
├── config.py            # Grid settings (Rows, Cols, Delay)
├── algorithms/          # Search logic implementations
│   ├── bfs.py
│   ├── dfs.py
│   ├── ucs.py
│   ├── dls.py
│   ├── iddfs.py
│   └── bidirectional.py
├── gui/
│   ├── visualizer.py    # Tkinter drawing functions
│   └── colors.py        # Logic-to-color mapping
└── utils/
    └── movement.py      # Movement coordinate constants
