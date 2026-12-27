# pylint: disable=redefined-outer-name
import pytest
from src.song import Song


@pytest.fixture
def song_one() -> Song:
    """Fixture for a Song instance."""
    return Song(
        title="Song 2",
        artist="Artist 2",
        streams=2000000,
        release_year=2005,
        genre="pop",
        bpm=130
    )


@pytest.fixture
def song_two() -> Song:
    """Fixture for a Song instance."""
    return Song(
        title="Song 1",
        artist="Artist 1",
        streams=1000000,
        release_year=2020,
        genre="pop",
        bpm=130
    )


@pytest.fixture
def song_three() -> Song:
    """Fixture for a Song instance."""
    return Song(
        title="Song 3",
        artist="Artist 3",
        streams=3000000,
        release_year=1995,
        genre="alt rock",
        bpm=90
    )


def test_init(song_one: Song) -> None:
    """Test the initialization of a Song instance."""
    assert song_one.title == "Song 2"
    assert song_one.artist == "Artist 2"
    assert song_one.streams == 2000000
    assert song_one.release_year == 2005
    assert song_one.genre == "pop"
    assert song_one.bpm == 130


def test_str(song_one: Song) -> None:
    """Test the string representation of a Song instance."""
    assert str(song_one) == "Song 2 by Artist 2"


def test_is_fast_song(song_one: Song, song_three: Song) -> None:
    """Test the is_fast_song method."""
    assert song_one.is_fast_song() is True
    assert song_three.is_fast_song() is False


def test_is_old_song(song_one: Song, song_three: Song) -> None:
    """Test the is_old_song method."""
    assert song_one.is_old_song() is False
    assert song_three.is_old_song() is True


def test_get_song_age(song_one: Song, song_three: Song) -> None:
    """Test the get_song_age method."""
    assert song_one.get_song_age(2024) == 19
    assert song_three.get_song_age(2024) == 29


def test_is_genre(song_one: Song, song_three: Song) -> None:
    """Test the is_genre method."""
    assert song_one.is_genre("pop") is True
    assert song_three.is_genre("alt rock") is True
    assert song_one.is_genre("alt rock") is False


def test_invalid_genre(song_one: Song) -> None:
    """Test the is_genre method with an invalid genre."""
    with pytest.raises(ValueError):
        song_one.is_genre("invalid genre")


def test_compare_streams(song_one: Song, song_two: Song, song_three: Song) -> None:
    """Test the compare_streams method."""
    assert song_one.compare_streams(song_two) == 1000000
    assert song_two.compare_streams(song_one) == -1000000
    assert song_one.compare_streams(song_three) == -1000000
    assert song_three.compare_streams(song_one) == 1000000
    assert song_one.compare_streams(song_one) == 0

def test_tempo_category() -> None:
    """Test fast, moderate, and slow BPM categories."""
    song = Song("Test", "Artist", 1000, 2020, "pop", 121)
    assert song.tempo_category == "Fast"

    song.bpm = 120
    assert song.tempo_category == "Moderate"

    song.bpm = 80
    assert song.tempo_category == "Moderate"

    song.bpm = 79
    assert song.tempo_category == "Slow"


def test_age() -> None:
    """Test the calculated song age."""
    from datetime import date

    song = Song("Test", "Artist", 1000, 2000, "pop", 100)
    assert song.age == date.today().year - 2000