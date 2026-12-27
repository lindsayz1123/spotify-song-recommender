"""Tests for the NonUSSong class."""

from src.song import Song
from src.non_us_song import NonUSSong


def test_initialization() -> None:
    """This function tests initialization of a NonUSSong."""
    song: NonUSSong = NonUSSong(
        "Blinding Lights", "The Weeknd",
        5_260_000_000, 2019, "Pop", 171, "Canada"
    )

    assert song.title == "Blinding Lights"
    assert song.artist_country == "Canada"
    assert song.streams == 5_260_000_000


def test_is_non_us() -> None:
    """This function tests identifying a non-US artist."""
    song: NonUSSong = NonUSSong(
        "Shape of You", "Ed Sheeran",
        4_900_000_000, 2017, "Pop", 96, "UK"
    )

    assert song.is_non_us is True


def test_inheritance() -> None:
    """This function tests inheritance from Song."""
    song: NonUSSong = NonUSSong(
        "One Dance", "Drake",
        3_920_000_000, 2016, "Pop", 104, "Canada"
    )

    assert isinstance(song, Song)


def test_from_song() -> None:
    """This function tests copying a NonUSSong using a class method."""
    original: NonUSSong = NonUSSong(
        "Blinding Lights", "The Weeknd",
        5_260_000_000, 2019, "Pop", 171, "Canada"
    )

    copied: NonUSSong = NonUSSong.from_song(original)

    assert isinstance(copied, NonUSSong)
    assert copied.title == original.title
    assert copied.artist == original.artist
    assert copied.streams == original.streams
    assert copied.release_year == original.release_year
    assert copied.genre == original.genre
    assert copied.bpm == original.bpm
    assert copied.artist_country == original.artist_country
    assert copied is not original


def test_comparison() -> None:
    """This function tests inherited song comparison methods."""
    first: NonUSSong = NonUSSong(
        "Song A", "Artist A", 1000, 2020, "Pop", 120, "UK"
    )

    second: NonUSSong = NonUSSong(
        "Song B", "Artist B", 2000, 2021, "Pop", 130, "Canada"
    )

    assert first < second
    assert first != second