# Strict movement order per assignment requirements:
# 1. Up, 2. Right, 3. Bottom, 4. Bottom-Right (Diagonal), 5. Left, 6. Top-Left (Diagonal)
MOVEMENTS = [
    (-1, 0),  # Up
    (0, 1),   # Right
    (1, 0),   # Bottom
    (1, 1),   # Bottom-Right (Main Diagonal)
    (0, -1),  # Left
    (-1, -1)  # Top-Left (Main Diagonal)
]