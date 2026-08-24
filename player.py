from piece import Piece


class Player:
    PIECES_PER_PLAYER = 4

    def __init__(self, colour):
        self.colour = colour
        self.pieces = [Piece(piece_id=i) for i in range(self.PIECES_PER_PLAYER)]

    def __str__(self):
        return self.colour.label

    def movable_pieces(self, roll):
        return [piece for piece in self.pieces if piece.can_move(roll)]

    def has_won(self):
        return all(piece.is_home() for piece in self.pieces)

    def pieces_in_base(self):
        return [piece for piece in self.pieces if piece.is_in_base()]

    def pieces_home(self):
        return [piece for piece in self.pieces if piece.is_home()]
