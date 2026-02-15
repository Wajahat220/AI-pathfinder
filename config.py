ROWS = 8
COLS = 10
DELAY = 0.05

def get_best_case():
    # Target is right next to start - easy for ALL algos
    return {
        'start': (5, 7),
        'target': (5, 6),
        'walls': []
    }

def get_worst_case():
    # Target is far away behind a barrier
    return {
        'start': (7, 9),
        'target': (0, 0),
        'walls': [(i, 5) for i in range(1, ROWS)]
    }