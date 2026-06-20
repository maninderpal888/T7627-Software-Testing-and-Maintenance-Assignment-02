"""10-Pin Bowling Game Scoring Engine.

This module provides a `BowlingGame` class to calculate the score of a single
player's 10-pin bowling game. The class tracks all rolls and calculates the
total score according to standard bowling rules, including strikes, spares,
and the special rules for the 10th frame.

Features:
- Automatic strike and spare detection.
- Correct bonus scoring (next 2 balls for a strike, next 1 ball for a spare).
- 10th frame special rules (allows up to 3 balls).
- Score calculation for a perfect game (300).
- Input validation for rolls.

Example:
    game = BowlingGame()
    game.roll(10)  # Strike
    game.roll(7)
    game.roll(3)  # Spare
    # Frame 1: 10 + (7 + 3) = 20
    # Frame 2: 7 + 3 + (next ball)
    # To calculate the full score, more rolls are needed.
    # Let's roll a full game.
    game = BowlingGame()
    rolls = [10, 7, 3, 9, 0, 10, 0, 8, 8, 2, 0, 6, 10, 10, 10, 8, 1]
    for roll in rolls:
        game.roll(roll)
    print(game.score())
"""

PINS_IN_FRAME = 10
FRAMES_IN_GAME = 10

class BowlingGame:
    """Represents a single 10-pin bowling game.

    This class manages the state of a game by recording each roll and
    calculating the score on demand. It encapsulates all the rules for
    scoring, including complex scenarios involving strikes and spares.

    Attributes:
        rolls (list[int]): A list of integers representing the number of pins
                           knocked down in each roll.
    """

    def __init__(self):
        """Initializes a new, empty bowling game."""
        self.rolls = []

    def roll(self, pins: int):
        """Records a roll and validates the number of pins.

        This method appends the number of pins for a roll to the game's history.
        It performs validation to ensure the number of pins is valid and that
        the rolls within a single frame are legitimate.

        Args:
            pins (int): The number of pins knocked down in the roll.
                        Must be an integer between 0 and 10.

        Raises:
            ValueError: If `pins` is not between 0 and 10, or if the sum of
                        pins in an open frame exceeds 10.
        """
        if not 0 <= pins <= PINS_IN_FRAME:
            raise ValueError(f"Pins must be an integer between 0 and {PINS_IN_FRAME}.")

        # This logic determines if the current roll is the second ball of an
        # open frame in frames 1-9 and validates its pin count.
        roll_in_frame = 0
        frame_index = 0
        i = 0
        while i < len(self.rolls):
            if frame_index >= FRAMES_IN_GAME - 1:  # Stop check for the 10th frame
                break
            
            if self.rolls[i] == PINS_IN_FRAME:  # Strike
                frame_index += 1
                i += 1
                roll_in_frame = 0
            else:
                i += 1
                roll_in_frame += 1
                if roll_in_frame == 2:
                    frame_index += 1
                    roll_in_frame = 0
        
        if roll_in_frame == 1:
            if self.rolls[-1] + pins > PINS_IN_FRAME:
                raise ValueError("A frame's rolls cannot exceed 10 pins.")

        self.rolls.append(pins)

    def score(self) -> int:
        """Calculates and returns the total score for the game.

        This method iterates through the game's rolls frame by frame and
        computes the final score based on the rules of 10-pin bowling.
        It correctly applies bonuses for strikes and spares.

        Returns:
            int: The total score for the game based on the rolls recorded so far.
                 Returns 0 for an empty game. A perfect game scores 300.
        """
        total_score = 0
        roll_index = 0
        for _ in range(FRAMES_IN_GAME):
            if roll_index >= len(self.rolls):
                break  # Game is not complete, score what is available.

            if self._is_strike(roll_index):
                total_score += PINS_IN_FRAME + self._strike_bonus(roll_index)
                roll_index += 1
            elif self._is_spare(roll_index):
                total_score += PINS_IN_FRAME + self._spare_bonus(roll_index)
                roll_index += 2
            else:
                total_score += self._open_frame_score(roll_index)
                roll_index += 2
                
        return total_score

    def _is_strike(self, roll_index: int) -> bool:
        """Checks if the roll at the given index is a strike.

        Args:
            roll_index (int): The index in the `rolls` list to check.

        Returns:
            bool: True if the roll is a strike, False otherwise.
        """
        return self.rolls[roll_index] == PINS_IN_FRAME

    def _is_spare(self, roll_index: int) -> bool:
        """Checks if the frame starting at the given roll index is a spare.

        A spare requires two rolls in a frame that sum to 10.

        Args:
            roll_index (int): The starting index of the frame to check.

        Returns:
            bool: True if the frame is a spare, False otherwise.
        """
        if roll_index + 1 < len(self.rolls):
            return self.rolls[roll_index] + self.rolls[roll_index + 1] == PINS_IN_FRAME
        return False

    def _strike_bonus(self, roll_index: int) -> int:
        """Calculates the bonus for a strike (sum of the next two rolls).

        Args:
            roll_index (int): The index of the strike roll.

        Returns:
            int: The bonus points for the strike. Returns 0 if the bonus rolls
                 have not been played yet.
        """
        if roll_index + 2 < len(self.rolls):
            return self.rolls[roll_index + 1] + self.rolls[roll_index + 2]
        return 0

    def _spare_bonus(self, roll_index: int) -> int:
        """Calculates the bonus for a spare (the next single roll).

        Args:
            roll_index (int): The starting index of the spare frame.

        Returns:
            int: The bonus points for the spare. Returns 0 if the bonus roll
                 has not been played yet.
        """
        if roll_index + 2 < len(self.rolls):
            return self.rolls[roll_index + 2]
        return 0

    def _open_frame_score(self, roll_index: int) -> int:
        """Calculates the score for an open frame (sum of its two rolls).

        Args:
            roll_index (int): The starting index of the open frame.

        Returns:
            int: The score for the open frame. Returns 0 if the frame is
                 not complete.
        """
        if roll_index + 1 < len(self.rolls):
            return self.rolls[roll_index] + self.rolls[roll_index + 1]
        return 0