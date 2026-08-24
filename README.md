# Ludo Game in Python

A simple desktop Ludo game built with **Python** and **Pygame**.

I created this project to practise object-oriented programming, game logic, event handling, file handling, and graphical user interfaces in Python.

## Screenshot

Add a screenshot of the running game here after cloning the project.

```text
assets/ludo-game.png
```

## Features

- Four-player local Ludo game
- Dice roll using the keyboard
- Click a piece to move it
- A player must roll 6 to bring a piece out of the base
- Rolling 6 gives another turn
- Pieces can capture opponent pieces
- Captured pieces return to their base
- A piece must get the exact roll needed to reach home
- The game detects the winner
- Board movement data is stored in a CSV file
- Clean object-oriented project structure

## Tech Stack

- Python
- Pygame
- CSV
- Object-Oriented Programming

## Project Structure

```text
ludo-portfolio/
│
├── data/
│   └── track.csv
│
├── board.py
├── cell.py
├── colour.py
├── ludo.py
├── piece.py
├── player.py
├── requirements.txt
└── README.md
```

## How the Project Works

The project is divided into small Python classes.

- `Ludo` controls the game loop, dice rolls, turns, captures, and winner detection.
- `Board` draws the Ludo board and converts piece positions into board cells.
- `Player` stores the four pieces belonging to each player.
- `Piece` stores the position and movement rules for one Ludo piece.
- `Cell` represents one cell on the board.
- `Colour` stores the four player colours.
- `track.csv` stores the coordinates of the 52 cells on the main Ludo track.

This structure keeps the game logic separate from the board drawing code.

## Installation

Make sure Python 3 is installed.

Clone the repository:

```bash
git clone https://github.com/your-username/ludo-python.git
cd ludo-python
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

Install the required package:

```bash
pip install -r requirements.txt
```

## Run the Game

```bash
python ludo.py
```

## Controls

- Press `SPACE` to roll the dice.
- Click one of the highlighted pieces to move it.
- Press `ESC` to close the game.

## Ludo Rules Used in This Project

A piece starts inside the player's base.

A player must roll a 6 before a piece can enter the board.

After entering the board, the piece moves around the main track. When it finishes the main track, it enters its own coloured home lane.

If a piece lands on an opponent piece, the opponent piece is sent back to its base.

A player must roll the exact number needed for a piece to reach home.

The first player to move all four pieces home wins.

## What I Learned

This project helped me practise:

- designing Python classes
- separating game logic from drawing code
- handling keyboard and mouse events with Pygame
- working with coordinates and grid-based layouts
- reading game data from CSV files
- managing turns and game state
- writing cleaner and more reusable Python code

## Possible Future Improvements

- Add a dice animation
- Add sound effects
- Add a start menu
- Let users choose the number of players
- Add safe cells
- Add computer-controlled players
- Add restart and new-game buttons
- Add unit tests for the game logic
- Improve the board graphics

## Portfolio Note

This is a learning project built to demonstrate practical Python programming and basic game development with Pygame.

## License

This project is open for learning and personal use.
