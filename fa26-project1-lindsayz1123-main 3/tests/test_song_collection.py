"""Tests for the SongCollection class."""

import pytest
from typing import Iterator, Iterable

from src.song import Song
from src.song_collection import SongCollection


def test_iteration() -> None:
    """This function tests iteration through a song collection."""
    first: Song = Song(
        "Song A", "Artist A", 1000, 2020, "Pop", 120
    )
    second: Song = Song(
        "Song B", "Artist B", 2000, 2021, "Pop", 130
    )

    collection: SongCollection = SongCollection([first, second])

    titles: list[str] = []

    for song in collection:
        titles.append(song.title)

    assert titles == ["Song A", "Song B"]


def test_empty_collection() -> None:
    """This function tests an empty song collection."""
    collection: SongCollection = SongCollection([])

    assert list(collection) == []


def test_iterable_interface() -> None:
    """This function tests implementation of the Iterable interface."""
    collection: SongCollection = SongCollection([])

    assert isinstance(collection, Iterable)


def test_independent_iterators() -> None:
    """This function tests that iterators operate independently."""
    song: Song = Song(
        "Song A", "Artist A", 1000, 2020, "Pop", 120
    )

    collection: SongCollection = SongCollection([song])

    first: Iterator[Song] = iter(collection)
    second: Iterator[Song] = iter(collection)

    assert next(first) is song
    assert next(second) is song


def test_stop_iteration() -> None:
    """This function tests stopping after the last song."""
    song: Song = Song(
        "Song A", "Artist A", 1000, 2020, "Pop", 120
    )

    collection: SongCollection = SongCollection([song])
    iterator: Iterator[Song] = iter(collection)

    assert next(iterator) is song

    with pytest.raises(StopIteration):
        next(iterator)


def test_sorting() -> None:
    """This function tests sorting a collection by stream count."""
    first: Song = Song(
        "Song A", "Artist A", 1000, 2020, "Pop", 120
    )
    second: Song = Song(
        "Song B", "Artist B", 3000, 2021, "Pop", 130
    )
    third: Song = Song(
        "Song C", "Artist C", 2000, 2022, "Rock", 140
    )

    collection: SongCollection = SongCollection(
        [first, second, third]
    )

    ranked: list[Song] = sorted(collection, reverse=True)

    assert ranked == [second, third, first]


def test_list_copy() -> None:
    """This function tests that the original list is copied."""
    song: Song = Song(
        "Song A", "Artist A", 1000, 2020, "Pop", 120
    )

    songs: list[Song] = [song]
    collection: SongCollection = SongCollection(songs)

    songs.clear()

    assert len(list(collection)) == 1


def test_repeated_iteration() -> None:
    """This function tests iterating over a collection multiple times."""
    song: Song = Song(
        "Song A", "Artist A", 1000, 2020, "Pop", 120
    )

    collection: SongCollection = SongCollection([song])

    assert list(collection) == [song]
    assert list(collection) == [song]