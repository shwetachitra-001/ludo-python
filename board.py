import csv
from pathlib import Path

import pygame

from cell import Cell


class Board:
    GRID_SIZE = 15
    CELL_SIZE = 46
    BORDER_SIZE = 2

    MAIN_TRACK_LENGTH = 52
    HOME_START = 52
    HOME_END = 56
    HOME_POSITION = 57

    START_OFFSETS = {
        "RED": 0,
        "GREEN": 13,
        "YELLOW": 26,
        "BLUE": 39,
    }

    HOME_LANES = {
        "RED": [(7, 1), (7, 2), (7, 3), (7, 4), (7, 5)],
        "GREEN": [(1, 7), (2, 7), (3, 7), (4, 7), (5, 7)],
        "YELLOW": [(7, 13), (7, 12), (7, 11), (7, 10), (7, 9)],
        "BLUE": [(13, 7), (12, 7), (11, 7), (10, 7), (9, 7)],
    }

    BASE_AREAS = {
        "RED": (0, 0),
        "GREEN": (0, 9),
        "YELLOW": (9, 9),
        "BLUE": (9, 0),
    }

    BASE_PIECE_CELLS = {
        "RED": [(2, 2), (2, 4), (4, 2), (4, 4)],
        "GREEN": [(2, 10), (2, 12), (4, 10), (4, 12)],
        "YELLOW": [(10, 10), (10, 12), (12, 10), (12, 12)],
        "BLUE": [(10, 2), (10, 4), (12, 2), (12, 4)],
    }

    HOME_CENTERS = {
        "RED": (6, 6),
        "GREEN": (6, 8),
        "YELLOW": (8, 8),
        "BLUE": (8, 6),
    }

    def __init__(self, screen, data_dir):
        self.screen = screen
        self.data_dir = Path(data_dir)
        self.width = self.GRID_SIZE * self.CELL_SIZE + (self.GRID_SIZE - 1) * self.BORDER_SIZE
        self.height = self.width
        self.track = self._load_track()

    def _load_track(self):
        track_file = self.data_dir / "track.csv"
        track = {}

        with track_file.open(newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                track[int(row["step"])] = (int(row["row"]), int(row["col"]))

        return track

    def _cell(self, row, col):
        return Cell(row, col, self.CELL_SIZE, self.BORDER_SIZE)

    def _draw_cell(self, row, col, colour):
        self._cell(row, col).draw(self.screen, colour)

    def draw(self):
        self.screen.fill(pygame.Color("black"))
        self._draw_background()
        self._draw_main_track()
        self._draw_home_lanes()
        self._draw_centre()
        self._draw_start_markers()

    def _draw_background(self):
        for row in range(self.GRID_SIZE):
            for col in range(self.GRID_SIZE):
                self._draw_cell(row, col, pygame.Color("white"))

        self._draw_base("RED", pygame.Color("red"))
        self._draw_base("GREEN", pygame.Color("green"))
        self._draw_base("YELLOW", pygame.Color("gold"))
        self._draw_base("BLUE", pygame.Color("skyblue"))

    def _draw_base(self, colour_name, colour):
        start_row, start_col = self.BASE_AREAS[colour_name]

        for row in range(start_row, start_row + 6):
            for col in range(start_col, start_col + 6):
                self._draw_cell(row, col, colour)

        for row in range(start_row + 1, start_row + 5):
            for col in range(start_col + 1, start_col + 5):
                self._draw_cell(row, col, pygame.Color("white"))

    def _draw_main_track(self):
        for row, col in self.track.values():
            self._draw_cell(row, col, pygame.Color("white"))

    def _draw_home_lanes(self):
        colours = {
            "RED": pygame.Color("red"),
            "GREEN": pygame.Color("green"),
            "YELLOW": pygame.Color("gold"),
            "BLUE": pygame.Color("skyblue"),
        }

        for colour_name, cells in self.HOME_LANES.items():
            for row, col in cells:
                self._draw_cell(row, col, colours[colour_name])

    def _draw_centre(self):
        step = self.CELL_SIZE + self.BORDER_SIZE
        left = 6 * step
        top = 6 * step
        size = 3 * self.CELL_SIZE + 2 * self.BORDER_SIZE
        cx = left + size // 2
        cy = top + size // 2

        pygame.draw.polygon(
            self.screen,
            pygame.Color("red"),
            [(left, top), (left, top + size), (cx, cy)],
        )
        pygame.draw.polygon(
            self.screen,
            pygame.Color("green"),
            [(left, top), (left + size, top), (cx, cy)],
        )
        pygame.draw.polygon(
            self.screen,
            pygame.Color("gold"),
            [(left + size, top), (left + size, top + size), (cx, cy)],
        )
        pygame.draw.polygon(
            self.screen,
            pygame.Color("skyblue"),
            [(left, top + size), (left + size, top + size), (cx, cy)],
        )

    def _draw_start_markers(self):
        start_cells = {
            "RED": self.track[0],
            "GREEN": self.track[13],
            "YELLOW": self.track[26],
            "BLUE": self.track[39],
        }

        colours = {
            "RED": pygame.Color("red"),
            "GREEN": pygame.Color("green"),
            "YELLOW": pygame.Color("gold"),
            "BLUE": pygame.Color("skyblue"),
        }

        for colour_name, (row, col) in start_cells.items():
            x, y = self._cell(row, col).pixel_position
            pygame.draw.circle(
                self.screen,
                colours[colour_name],
                (x + self.CELL_SIZE // 2, y + self.CELL_SIZE // 2),
                8,
            )

    def piece_cell(self, player_colour, piece_position):
        colour_name = player_colour.label

        if 0 <= piece_position < self.MAIN_TRACK_LENGTH:
            global_step = (
                piece_position + self.START_OFFSETS[colour_name]
            ) % self.MAIN_TRACK_LENGTH
            return self.track[global_step]

        if self.HOME_START <= piece_position <= self.HOME_END:
            home_index = piece_position - self.HOME_START
            return self.HOME_LANES[colour_name][home_index]

        if piece_position == self.HOME_POSITION:
            return self.HOME_CENTERS[colour_name]

        return None

    def base_piece_cell(self, player_colour, piece_id):
        return self.BASE_PIECE_CELLS[player_colour.label][piece_id]

    def draw_piece(self, player, piece, selected=False):
        if piece.is_in_base():
            row, col = self.base_piece_cell(player.colour, piece.piece_id)
        else:
            cell = self.piece_cell(player.colour, piece.position)
            if cell is None:
                return
            row, col = cell

        center = self._cell(row, col).center
        radius = 15

        if selected:
            pygame.draw.circle(
                self.screen,
                pygame.Color("black"),
                center,
                radius + 4,
            )

        pygame.draw.circle(
            self.screen,
            player.colour.pygame_colour,
            center,
            radius,
        )
        pygame.draw.circle(
            self.screen,
            pygame.Color("black"),
            center,
            radius,
            2,
        )

    def piece_at_pixel(self, player, piece, mouse_position):
        if piece.is_in_base():
            row, col = self.base_piece_cell(player.colour, piece.piece_id)
        else:
            cell = self.piece_cell(player.colour, piece.position)
            if cell is None:
                return False
            row, col = cell

        center_x, center_y = self._cell(row, col).center
        mouse_x, mouse_y = mouse_position

        return (mouse_x - center_x) ** 2 + (mouse_y - center_y) ** 2 <= 22 ** 2
