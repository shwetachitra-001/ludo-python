class Piece:
    """A single Ludo piece.

    position:
        -1   -> inside the base
        0-51 -> on the main track
        52-56 -> in the player's home lane
        57   -> home
    """

    START_POSITION = -1
    HOME_POSITION = 57

    def __init__(self, piece_id):
        self.piece_id = piece_id
        self.position = self.START_POSITION

    def is_in_base(self):
        return self.position == self.START_POSITION

    def is_on_board(self):
        return 0 <= self.position < self.HOME_POSITION

    def is_home(self):
        return self.position == self.HOME_POSITION

    def can_move(self, roll):
        if self.is_home():
            return False

        if self.is_in_base():
            return roll == 6

        return self.position + roll <= self.HOME_POSITION

    def move(self, roll):
        if not self.can_move(roll):
            return False

        if self.is_in_base():
            self.position = 0
        else:
            self.position += roll

        return True

    def send_to_base(self):
        if not self.is_home():
            self.position = self.START_POSITION
