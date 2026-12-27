
"""Tests for the RecommendedSong subclass."""

from src.song import Song
from src.recommended_song import RecommendedSong


def test_inheritance() -> None:
    """Check that RecommendedSong inherits from Song."""
    song = RecommendedSong(
        "Test", "Artist", 1000, 2020, "pop", 100
    )
    assert isinstance(song, Song)


def test_same_genre_and_bpm() -> None:
    """Test maximum similarity."""
    first = RecommendedSong(
        "A", "Artist", 1000, 2020, "pop", 100
    )
    second = Song("B", "Artist", 1000, 2020, "pop", 100)

    assert first.similarity_score(second) == 100


def test_same_genre_different_bpm() -> None:
    """Test similarity with different tempos."""
    first = RecommendedSong(
        "A", "Artist", 1000, 2020, "pop", 100
    )
    second = Song("B", "Artist", 1000, 2020, "pop", 110)

    assert first.similarity_score(second) == 90


def test_different_genre() -> None:
    """Test similarity without a genre match."""
    first = RecommendedSong(
        "A", "Artist", 1000, 2020, "pop", 100
    )
    second = Song(
        "B", "Artist", 1000, 2020, "alt rock", 100
    )

    assert first.similarity_score(second) == 30


def test_large_bpm_difference() -> None:
    """Test that similarity cannot become negative."""
    first = RecommendedSong(
        "A", "Artist", 1000, 2020, "pop", 80
    )
    second = Song(
        "B", "Artist", 1000, 2020, "alt rock", 180
    )

    assert first.similarity_score(second) == 0
