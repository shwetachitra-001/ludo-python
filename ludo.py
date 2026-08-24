import random
import sys
from pathlib import Path

import pygame

from board import Board
from colour import Colour
from player import Player


class Ludo:
    FPS = 60

    def __init__(self):
        pygame.init()

        project_dir = Path(__file__).resolve().parent
        board_size = (
            Board.GRID_SIZE * Board.CELL_SIZE
            + (Board.GRID_SIZE - 1) * Board.BORDER_SIZE
        )

        self.screen = pygame.display.set_mode((board_size, board_size + 90))
        pygame.display.set_caption("Ludo")

        self.board_surface = self.screen.subsurface((0, 0, board_size, board_size))
        self.board = Board(self.board_surface, project_dir / "data")

        self.players = [
            Player(Colour.RED),
            Player(Colour.GREEN),
            Player(Colour.YELLOW),
            Player(Colour.BLUE),
        ]

        self.current_player_index = 0
        self.roll_value = None
        self.waiting_for_piece = False
        self.message = "Press SPACE to roll the dice."
        self.winner = None

        self.font = pygame.font.Font(None, 30)
        self.big_font = pygame.font.Font(None, 42)
        self.clock = pygame.time.Clock()

    @property
    def current_player(self):
        return self.players[self.current_player_index]

    def run(self):
        running = True

        while running:
            self.clock.tick(self.FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

                    if (
                        event.key == pygame.K_SPACE
                        and not self.waiting_for_piece
                        and self.winner is None
                    ):
                        self.roll_dice()

                elif (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                    and self.waiting_for_piece
                ):
                    self.handle_piece_click(event.pos)

            self.draw()
            pygame.display.flip()

        pygame.quit()
        sys.exit()

    def roll_dice(self):
        self.roll_value = random.randint(1, 6)
        movable = self.current_player.movable_pieces(self.roll_value)

        if not movable:
            self.message = (
                f"{self.current_player} rolled {self.roll_value}. "
                "No piece can move."
            )
            self.finish_turn(extra_turn=False)
            return

        self.waiting_for_piece = True
        self.message = (
            f"{self.current_player} rolled {self.roll_value}. "
            "Click a highlighted piece."
        )

    def handle_piece_click(self, mouse_position):
        board_height = self.board.height

        if mouse_position[1] >= board_height:
            return

        local_mouse = mouse_position

        movable = self.current_player.movable_pieces(self.roll_value)

        for piece in movable:
            if self.board.piece_at_pixel(self.current_player, piece, local_mouse):
                self.move_piece(piece)
                break

    def move_piece(self, piece):
        piece.move(self.roll_value)
        self.handle_capture(piece)

        if self.current_player.has_won():
            self.winner = self.current_player
            self.waiting_for_piece = False
            self.message = f"{self.current_player} wins! Press ESC to close."
            return

        extra_turn = self.roll_value == 6
        self.finish_turn(extra_turn=extra_turn)

    def handle_capture(self, moved_piece):
        if not (0 <= moved_piece.position < Board.MAIN_TRACK_LENGTH):
            return

        moved_cell = self.board.piece_cell(
            self.current_player.colour,
            moved_piece.position,
        )

        for player in self.players:
            if player is self.current_player:
                continue

            for piece in player.pieces:
                if not (0 <= piece.position < Board.MAIN_TRACK_LENGTH):
                    continue

                other_cell = self.board.piece_cell(player.colour, piece.position)

                if other_cell == moved_cell:
                    piece.send_to_base()

    def finish_turn(self, extra_turn):
        self.waiting_for_piece = False

        if extra_turn:
            self.message = (
                f"{self.current_player} rolled a 6. "
                "Press SPACE to roll again."
            )
        else:
            self.current_player_index = (
                self.current_player_index + 1
            ) % len(self.players)
            self.message = (
                f"{self.current_player}'s turn. "
                "Press SPACE to roll."
            )

        self.roll_value = None

    def draw(self):
        self.board.draw()

        movable = []
        if self.waiting_for_piece and self.roll_value is not None:
            movable = self.current_player.movable_pieces(self.roll_value)

        for player in self.players:
            for piece in player.pieces:
                selected = player is self.current_player and piece in movable
                self.board.draw_piece(player, piece, selected=selected)

        board_height = self.board.height

        pygame.draw.rect(
            self.screen,
            pygame.Color("white"),
            pygame.Rect(0, board_height, self.board.width, 90),
        )

        turn_text = self.big_font.render(
            f"Turn: {self.current_player}",
            True,
            pygame.Color("black"),
        )
        self.screen.blit(turn_text, (15, board_height + 8))

        if self.roll_value is not None:
            roll_text = self.big_font.render(
                f"Dice: {self.roll_value}",
                True,
                pygame.Color("black"),
            )
            self.screen.blit(
                roll_text,
                (self.board.width - roll_text.get_width() - 15, board_height + 8),
            )

        message_text = self.font.render(
            self.message,
            True,
            pygame.Color("black"),
        )
        self.screen.blit(message_text, (15, board_height + 52))


if __name__ == "__main__":
    Ludo().run()
