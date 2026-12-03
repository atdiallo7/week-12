import numpy as np
from IPython.display import clear_output
import time
import seaborn as sns
import matplotlib.pyplot as plt


def update_board(current_board):
    """
    Run one step of Conway's Game of Life.

    Each cell looks at its 8 neighbors (cells beyond the edge of the board
    count as dead):

    - A living cell with 2 or 3 living neighbors survives.
    - A dead cell with exactly 3 living neighbors becomes alive.
    - Every other cell is dead in the next step.

    Parameters
    ----------
    current_board : numpy.ndarray
        A 2-D binary array, where 1 is a living cell and 0 is a dead cell.

    Returns
    -------
    numpy.ndarray
        A new binary array (same shape) with the next board state. The input
        array is not changed.
    """
    board = np.asarray(current_board).astype(int)
    n_rows, n_cols = board.shape

    # Pad with a border of dead cells so edge cells have 8 "neighbors"
    padded = np.pad(board, 1, mode="constant", constant_values=0)

    # Count living neighbors by adding up the board shifted in all 8
    # directions (every offset except (0, 0), the cell itself)
    neighbors = np.zeros_like(board)
    for d_row in (-1, 0, 1):
        for d_col in (-1, 0, 1):
            if d_row == 0 and d_col == 0:
                continue
            neighbors += padded[1 + d_row:1 + d_row + n_rows,
                                1 + d_col:1 + d_col + n_cols]

    survives = (board == 1) & ((neighbors == 2) | (neighbors == 3))
    is_born = (board == 0) & (neighbors == 3)

    updated_board = (survives | is_born).astype(int)

    return updated_board


def show_game(game_board, n_steps=10, pause=0.5):
    """
    Show `n_steps` of Conway's Game of Life, given the `update_board` function.

    Parameters
    ----------
    game_board : numpy.ndarray
        A binary array representing the initial starting conditions for
        Conway's Game of Life. In this array, 1 represents a "living" cell
        and 0 represents a "dead" cell.
    n_steps : int, optional
        Number of game steps to run through, by default 10
    pause : float, optional
        Number of seconds to wait between steps, by default 0.5
    """
    for step in range(n_steps):
        clear_output(wait=True)

        # update board
        game_board = update_board(game_board)

        # show board
        sns.heatmap(game_board, cmap='tab20c_r',
                    cbar=False, square=True, linewidths=1)
        plt.title(f'Board State at Step {step + 1}')
        plt.show()

        # wait for the next step
        if step + 1 < n_steps:
            time.sleep(pause)
