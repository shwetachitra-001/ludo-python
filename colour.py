from enum import Enum

import pygame


class Colour(Enum):
    RED = ("RED", "red")
    GREEN = ("GREEN", "green")
    YELLOW = ("YELLOW", "gold")
    BLUE = ("BLUE", "skyblue")

    @property
    def label(self):
        return self.value[0]

    @property
    def pygame_colour(self):
        return pygame.Color(self.value[1])
