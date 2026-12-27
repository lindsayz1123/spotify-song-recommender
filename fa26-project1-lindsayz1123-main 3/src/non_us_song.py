
"""Subclass for songs by artists from outside the United States."""

from src.song import Song
from typing import Self


class NonUSSong(Song):
    """Represent a song by an artist from outside the US."""

    def __init__(
        self,
        title: str,
        artist: str,
        streams: int,
        release_year: int,
        genre: str,
        bpm: int,
        artist_country: str,
    ) -> None:
        """Initialize song information and artist country."""
        super().__init__(
            title, artist, streams, release_year, genre, bpm
        )
        self.artist_country = artist_country

    @property
    def is_non_us(self) -> bool:
        """Return True if the artist is not from the United States."""
        return self.artist_country.strip().lower() not in {
            "us", "usa", "united states", "united states of america"
        }

    def __str__(self) -> str:
        """Return the song description with its artist country."""
        return (
            f"{super().__str__()} "
            f"({self.artist_country})"
        )
    
    @classmethod
    def from_song(cls, song: Song) -> Self:
     """This method copies a non-US song including its country."""
     if not isinstance(song, NonUSSong):
        raise ValueError("Artist country is required.")

     return cls(song.title, song.artist, song.streams,
               song.release_year, song.genre, song.bpm,
               song.artist_country)
