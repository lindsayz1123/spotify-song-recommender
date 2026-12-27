"""Song subclass for streaming popularity."""

from src.song import Song
from src.interfaces import Classifiable


class PopularSong(Song, Classifiable):
    """Represent a song with a streaming popularity classification."""

    @property
    def popularity_level(self) -> str:
        """Return a popularity category based on stream count."""
        if self.streams >= 3_000_000_000:
            return "Extremely Popular"
        if self.streams >= 2_000_000_000:
            return "Very Popular"
        return "Popular"
