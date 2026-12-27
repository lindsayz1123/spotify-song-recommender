
"""Tests for the PopularSong subclass."""

from src.song import Song
from src.popular_song import PopularSong


def test_inheritance() -> None:
    """Check that PopularSong inherits from Song."""
    song = PopularSong("Test", "Artist", 1000, 2020, "pop", 100)
    assert isinstance(song, Song)


def test_popularity_level() -> None:
    """Test all popularity categories."""
    song = PopularSong(
        "Test", "Artist", 3_500_000_000, 2020, "pop", 100
    )
    assert song.popularity_level == "Extremely Popular"

    song.streams = 2_500_000_000
    assert song.popularity_level == "Very Popular"

    song.streams = 1_500_000_000
    assert song.popularity_level == "Popular"


def test_popularity_boundaries() -> None:
    """Test popularity classification at thresholds."""
    song = PopularSong("Test", "Artist", 0, 2020, "pop", 100)

    song.streams = 3_000_000_000
    assert song.popularity_level == "Extremely Popular"

    song.streams = 2_000_000_000
    assert song.popularity_level == "Very Popular"
