import pygame


class Cell:
    def __init__(self, row, col, cell_size, border_size):
        self.row = row
        self.col = col
        self.cell_size = cell_size
        self.border_size = border_size

    @property
    def pixel_position(self):
        step = self.cell_size + self.border_size
        return self.col * step, self.row * step

    @property
    def center(self):
        x, y = self.pixel_position
        return (
            x + self.cell_size // 2,
            y + self.cell_size // 2,
        )

    def draw(self, screen, colour):
        x, y = self.pixel_position
        pygame.draw.rect(
            screen,
            colour,
            pygame.Rect(x, y, self.cell_size, self.cell_size),
        )
