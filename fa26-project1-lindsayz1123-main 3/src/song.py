from types import NotImplementedType
from typing import Self

class Song:
    """Represents a song from the Spotify Top 100 dataset."""
    def __init__(
            self,
            title: str,
            artist: str,
            streams: int,
            release_year: int,
            genre: str,
            bpm: int,
    ) -> None:
        self.title = title
        self.artist = artist
        self.streams = streams
        self.release_year = release_year
        self.genre = genre
        self.bpm = bpm

    def __str__(self) -> str:
        """Returns a description of the song."""
        return f"{self.title} by {self.artist}"

    def is_fast_song(self) -> bool:
        """Returns True if the song has a BPM greater than 120, otherwise False."""
        return self.bpm > 120

    def is_old_song(self) -> bool:
        """Returns True if the song was released before 2000, otherwise False."""
        return self.release_year < 2000
    
    def get_song_age(self, current_year: int) -> int:
        """Returns the age of the song in years."""
        return self.calculate_age(self.release_year, current_year)

    def is_genre(self, genre: str) -> bool:
        """Check whether the song matches a valid genre from the dataset."""
        valid_genres = [
            "pop", "indie pop", "synth-pop", "hip-hop",
            "alt rock", "r&b", "edm/pop", "latin pop",
            "pop rock", "pop punk", "indie rock",
            "afrobeats/pop", "reggaeton", "electropop",
            "nu-disco", "emo rap", "folk pop",
            "acoustic pop", "art pop", "art rock",
            "blues rock", "country/pop", "funk/pop",
            "grunge", "hip-hop/pop", "holiday pop",
            "indie folk", "k-pop/pop", "pop/country",
            "pop/dancehall", "pop/folk", "pop/funk",
            "pop rap", "pop/r&b", "pop/soul",
            "r&b/pop", "r&b/soul", "soul/r&b",
            "trap pop"
        ]
        genre = genre.strip().lower()

        if genre not in valid_genres:
            raise ValueError(f"Invalid genre: {genre}. Must be one of: {', '.join(valid_genres)}")

        return self.genre.strip().lower() == genre
    
    def compare_streams(self, other_song: "Song") -> int:
        """Compares the number of streams of this song with another song."""
        return self.streams - other_song.streams

    @property
    def age(self) -> int:
        """Return the song's age based on the current year."""
        from datetime import date
        return self.get_song_age(date.today().year)

    @property
    def tempo_category(self) -> str:
        """Classify a song as fast, moderate, or slow."""
        if self.bpm > 120:
            return "Fast"
        if self.bpm >= 80:
            return "Moderate"
        return "Slow"
    
    def __eq__(self, other: object) -> bool | NotImplementedType:
     """This method compares songs by stream count."""
     if not isinstance(other, Song):
        return NotImplemented
     return self.streams == other.streams

    def __lt__(self, other: object) -> bool | NotImplementedType:
     """This method orders songs by stream count."""
     if not isinstance(other, Song):
        return NotImplemented
     return self.streams < other.streams

    @staticmethod
    def calculate_age(release_year: int, current_year: int) -> int:
     """This method calculates age from two supplied years."""
     return current_year - release_year
    
    @classmethod
    def from_song(cls, song: "Song") -> Self:
     """This method creates an instance of the calling class from a song."""
     return cls(song.title, song.artist, song.streams,
               song.release_year, song.genre, song.bpm)


