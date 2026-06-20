
import unittest
from bowling_game import BowlingGame

class TestBowlingGame(unittest.TestCase):

    def setUp(self):
        """Initialize a new game object before each test."""
        self.game = BowlingGame()

    def _roll_many(self, pins, rolls):
        """Helper function to roll the ball multiple times."""
        for _ in range(rolls):
            self.game.roll(pins)

    # 1. Open Frames Tests
    def test_open_frame_3_plus_6(self):
        """Test a simple open frame with rolls 3 and 6, expecting score 9."""
        self.game.roll(3)
        self.game.roll(6)
        self._roll_many(0, 18)
        self.assertEqual(self.game.score(), 9, "Should score 9 for a 3-6 open frame")

    def test_open_frame_0_plus_5(self):
        """Test an open frame with rolls 0 and 5, expecting score 5."""
        self.game.roll(0)
        self.game.roll(5)
        self._roll_many(0, 18)
        self.assertEqual(self.game.score(), 5, "Should score 5 for a 0-5 open frame")

    def test_open_frame_1_plus_1(self):
        """Test a simple open frame with rolls 1 and 1, expecting score 2."""
        self.game.roll(1)
        self.game.roll(1)
        self._roll_many(0, 18)
        self.assertEqual(self.game.score(), 2, "Should score 2 for a 1-1 open frame")

    # 2. Spares Tests
    def test_simple_spare(self):
        """Test a single spare followed by a 5, expecting 15 for the frame."""
        self.game.roll(7)
        self.game.roll(3)  # Spare
        self.game.roll(5)
        self._roll_many(0, 17)
        self.assertEqual(self.game.score(), 20, "Should score 20 for a spare (7+3) followed by 5") # (7+3)+5 + 5 = 20

    def test_spare_0_plus_10(self):
        """Test a spare with 0 and 10 pins, followed by a 3."""
        self.game.roll(0)
        self.game.roll(10) # Spare
        self.game.roll(3)
        self._roll_many(0, 17)
        self.assertEqual(self.game.score(), 16, "Should score 16 for a spare (0+10) followed by 3") # (0+10)+3 + 3 = 16

    def test_spare_followed_by_strike(self):
        """Test a spare followed by a strike."""
        self.game.roll(9)
        self.game.roll(1)  # Spare
        self.game.roll(10) # Strike
        self.game.roll(3)
        self.game.roll(4)
        self._roll_many(0, 14)
        self.assertEqual(self.game.score(), 44, "Should correctly calculate spare bonus from a strike") # (9+1)+10 + 10+3+4 + 3+4 = 20 + 17 + 7 = 44

    def test_spare_at_end_of_game(self):
        """Test a spare in the final frame."""
        self._roll_many(0, 18)
        self.game.roll(4)
        self.game.roll(6) # Spare
        self.game.roll(5) # Bonus ball
        self.assertEqual(self.game.score(), 15, "Should score 15 for a spare in the last frame with a 5 bonus")

    def test_multiple_spares_in_sequence(self):
        """Test two consecutive spares."""
        self.game.roll(5)
        self.game.roll(5) # Spare, bonus is 8
        self.game.roll(8)
        self.game.roll(2) # Spare, bonus is 1
        self.game.roll(1)
        self._roll_many(0, 15)
        self.assertEqual(self.game.score(), 30, "Should correctly calculate consecutive spares") # (5+5)+8 + (8+2)+1 + 1 = 18 + 11 + 1 = 30

    # 3. Strikes Tests
    def test_simple_strike(self):
        """Test a single strike followed by an open frame."""
        self.game.roll(10) # Strike
        self.game.roll(3)
        self.game.roll(6)
        self._roll_many(0, 16)
        self.assertEqual(self.game.score(), 28, "Should score 28 for a strike followed by 3 and 6") # (10+3+6) + (3+6) = 19 + 9 = 28

    def test_consecutive_strikes(self):
        """Test two consecutive strikes (a 'double')."""
        self.game.roll(10) # Strike 1
        self.game.roll(10) # Strike 2
        self.game.roll(4)
        self.game.roll(2)
        self._roll_many(0, 14)
        # Frame 1: 10 + (10 + 4) = 24
        # Frame 2: 10 + (4 + 2) = 16
        # Frame 3: 4 + 2 = 6
        # Total = 24 + 16 + 6 = 46
        self.assertEqual(self.game.score(), 46, "Should correctly score consecutive strikes")

    def test_strike_plus_open_frame(self):
        """Test a strike followed by a simple open frame."""
        self.game.roll(10)
        self.game.roll(5)
        self.game.roll(4)
        self._roll_many(0, 16)
        # Frame 1: 10 + 5 + 4 = 19
        # Frame 2: 5 + 4 = 9
        # Total = 19 + 9 = 28
        self.assertEqual(self.game.score(), 28, "Should handle strike followed by an open frame")

    def test_strike_in_10th_frame(self):
        """Test a strike in the 10th frame, allowing 2 bonus balls."""
        self._roll_many(0, 18)
        self.game.roll(10) # Strike in 10th
        self.game.roll(5)
        self.game.roll(3)
        self.assertEqual(self.game.score(), 18, "Should score 18 for strike in 10th with 5 and 3 bonus")

    def test_multiple_consecutive_strikes(self):
        """Test three consecutive strikes (a 'turkey')."""
        self.game.roll(10)
        self.game.roll(10)
        self.game.roll(10)
        self.game.roll(2)
        self.game.roll(3)
        self._roll_many(0, 12)
        # Frame 1: 10 + 10 + 10 = 30
        # Frame 2: 10 + 10 + 2 = 22
        # Frame 3: 10 + 2 + 3 = 15
        # Frame 4: 2 + 3 = 5
        # Total = 30 + 22 + 15 + 5 = 72
        self.assertEqual(self.game.score(), 72, "Should correctly score a 'turkey'")

    def test_strike_followed_by_spare(self):
        """Test a strike followed by a spare."""
        self.game.roll(10) # Strike
        self.game.roll(7)
        self.game.roll(3) # Spare
        self.game.roll(4)
        self._roll_many(0, 15)
        # Frame 1: 10 + 7 + 3 = 20
        # Frame 2: 7 + 3 + 4 = 14
        # Frame 3: 4
        # Total = 20 + 14 + 4 = 38
        self.assertEqual(self.game.score(), 38, "Should correctly score a strike followed by a spare")

    def test_strike_spare_bonus_interaction(self):
        """Test complex interaction between strike and spare bonuses."""
        # F1: Strike
        self.game.roll(10)
        # F2: Spare
        self.game.roll(9)
        self.game.roll(1)
        # F3: Open
        self.game.roll(5)
        self.game.roll(3)
        self._roll_many(0, 14)
        # F1: 10 + (9+1) = 20
        # F2: (9+1) + 5 = 15
        # F3: 5+3 = 8
        # Total = 20 + 15 + 8 = 43
        self.assertEqual(self.game.score(), 43, "Should handle strike and spare bonus interaction")

    def test_strike_as_last_frame(self):
        """Test a game ending with a strike in the 10th frame."""
        self._roll_many(1, 18) # 9 frames of 1+1=2 points each = 18
        self.game.roll(10)
        self.game.roll(10)
        self.game.roll(10)
        # 9 * 2 = 18
        # 10th frame: 10 + 10 + 10 = 30
        # Total = 18 + 30 = 48
        self.assertEqual(self.game.score(), 48, "Should correctly score a game ending with a strike")

    # 4. 10th Frame Special Cases
    def test_10th_frame_strike_allows_two_bonus_balls(self):
        """Test that a strike in the 10th frame grants two bonus balls."""
        self._roll_many(0, 18)
        self.game.roll(10)
        self.game.roll(7)
        self.game.roll(2)
        self.assertEqual(self.game.score(), 19, "10th frame strike should add bonus balls correctly")

    def test_10th_frame_spare_allows_one_bonus_ball(self):
        """Test that a spare in the 10th frame grants one bonus ball."""
        self._roll_many(0, 18)
        self.game.roll(5)
        self.game.roll(5) # Spare
        self.game.roll(8)
        self.assertEqual(self.game.score(), 18, "10th frame spare should add bonus ball correctly")

    def test_10th_frame_open_frame_has_only_two_balls(self):
        """Test that an open 10th frame does not grant bonus balls."""
        self._roll_many(0, 18)
        self.game.roll(3)
        self.game.roll(4)
        # This test primarily checks that no error is raised for a 3rd roll
        # The score assertion confirms the frame is calculated correctly.
        self.assertEqual(self.game.score(), 7, "10th frame open should not have bonus balls")

    def test_10th_frame_three_strikes(self):
        """Test three consecutive strikes in the 10th frame."""
        self._roll_many(0, 18)
        self.game.roll(10)
        self.game.roll(10)
        self.game.roll(10)
        self.assertEqual(self.game.score(), 30, "Should score 30 for three strikes in the 10th frame")

    def test_10th_frame_strike_plus_spare(self):
        """Test a strike followed by a spare in the 10th frame."""
        self._roll_many(0, 18)
        self.game.roll(10)
        self.game.roll(7)
        self.game.roll(3) # Spare
        self.assertEqual(self.game.score(), 20, "Should score 20 for a strike and spare in the 10th frame")

    # 5. Perfect Game & Edge Cases
    def test_perfect_game(self):
        """Test a perfect game (12 strikes), expecting score 300."""
        self._roll_many(10, 12)
        self.assertEqual(self.game.score(), 300, "Should score 300 for a perfect game")

    def test_gutter_game(self):
        """Test a game of all gutter balls, expecting score 0."""
        self._roll_many(0, 20)
        self.assertEqual(self.game.score(), 0, "Should score 0 for a gutter game")

    def test_all_spares_with_5(self):
        """Test a game of all spares where each ball is 5 pins, plus a final 5."""
        self._roll_many(5, 21)
        self.assertEqual(self.game.score(), 150, "Should score 150 for all 5-pin spares")

    def test_mixed_game_complex_scenario(self):
        """Test a mixed game with strikes, spares, and open frames."""
        # F1: Strike -> 10 + (7+3) = 20
        self.game.roll(10)
        # F2: Spare -> 7 + 3 + 9 = 19
        self.game.roll(7)
        self.game.roll(3)
        # F3: Open -> 9 + 0 = 9
        self.game.roll(9)
        self.game.roll(0)
        # F4: Strike -> 10 + 10 + 8 = 28
        self.game.roll(10)
        # F5: Strike -> 10 + 8 + 2 = 20
        self.game.roll(10)
        # F6: Spare -> 8 + 2 + 1 = 11
        self.game.roll(8)
        self.game.roll(2)
        # F7: Open -> 1 + 1 = 2
        self.game.roll(1)
        self.game.roll(1)
        # F8: Strike -> 10 + 10 + 10 = 30
        self.game.roll(10)
        # F9: Strike -> 10 + 10 + 10 = 30
        self.game.roll(10)
        # F10: Strike, Strike, Strike -> 10 + 10 + 10 = 30
        self.game.roll(10)
        self.game.roll(10)
        self.game.roll(10)
        # Total = 20+19+9+28+20+11+2+30+30+30 = 199
        self.assertEqual(self.game.score(), 199, "Should correctly calculate a complex mixed game")

    # 6. Boundary Conditions
    def test_max_pins_in_frame_with_strikes(self):
        """Test max score in a frame (30) with three strikes."""
        self.game.roll(10)
        self.game.roll(10)
        self.game.roll(10)
        self._roll_many(0, 14)
        # First frame score is 30
        # We test the total score to confirm calculation
        self.assertEqual(self.game.score(), 60, "A frame score should not exceed 30")

    def test_roll_negative_pins_raises_error(self):
        """Test that rolling negative pins raises a ValueError."""
        with self.assertRaises(ValueError, msg="Should raise ValueError for negative pin counts"):
            self.game.roll(-1)

    def test_roll_more_than_10_pins_raises_error(self):
        """Test that rolling more than 10 pins raises a ValueError."""
        with self.assertRaises(ValueError, msg="Should raise ValueError for pin counts > 10"):
            self.game.roll(11)

    def test_roll_invalid_frame_score_raises_error(self):
        """Test that a frame's rolls summing to > 10 raises an error."""
        with self.assertRaises(ValueError, msg="Should raise ValueError for frame score > 10"):
            self.game.roll(5)
            self.game.roll(6)

    def test_game_completion_stops_after_10_frames(self):
        """Test that rolls after the game is complete do not affect score."""
        # A perfect game uses 12 rolls.
        self._roll_many(10, 12)
        # This roll should be ignored.
        self.game.roll(10)
        self.assertEqual(self.game.score(), 300, "Score should not change after game completion")


if __name__ == '__main__':
    # Note: This test suite is designed based on the prompt.
    # The existing `bowling_game-ForStudent.py` has an incomplete and buggy `score` method.
    # Therefore, many of these tests are expected to fail, which correctly
    # highlights the issues in the implementation that need to be fixed.
    unittest.main(argv=['first-arg-is-ignored'], exit=False)
