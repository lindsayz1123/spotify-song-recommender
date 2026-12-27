
"""Song subclass for music recommendations."""

from src.song import Song
from src.interfaces import Recommendable


class RecommendedSong(Song, Recommendable):
    """Represent a song that can be compared with other songs."""

    def similarity_score(self, other: Song) -> float:
        """Calculate similarity using genre and BPM."""
        score = 0.0

        if self.genre.lower() == other.genre.lower():
            score += 70

        bpm_difference = abs(self.bpm - other.bpm)
        score += max(0, 30 - bpm_difference)

        return score
