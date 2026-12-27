"""Iterable collection of Spotify songs."""

from typing import Iterable, Iterator
from src.song import Song


class SongCollection(Iterable[Song]):
    """Represents a collection of songs."""

    def __init__(self, songs: list[Song]) -> None:
        """This method initializes the collection."""
        self._songs: list[Song] = songs.copy()

    def __iter__(self) -> Iterator[Song]:
        """This method returns a new iterator over the songs."""
        return iter(self._songs)