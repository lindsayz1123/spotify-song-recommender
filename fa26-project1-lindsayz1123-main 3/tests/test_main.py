
"""Tests for the Spotify recommendation program."""

import csv

import pytest

from pathlib import Path

from src.main import main, load_songs, recommend_songs, get_non_us_songs
from src.song import Song
from src.non_us_song import NonUSSong



def test_load_songs() -> None:
    """Check that the actual CSV loads correctly."""
    songs = load_songs()

    assert len(songs) == 100
    assert all(isinstance(song, Song) for song in songs)
    assert songs[0].title == "Blinding Lights"
    assert songs[0].streams == 5_260_000_000


def test_recommendations() -> None:
    """Check sorting and exclusion of the selected song."""
    selected = Song("A", "Artist", 1000, 2020, "pop", 100)
    similar = Song("B", "Artist", 1000, 2020, "pop", 105)
    different = Song(
        "C", "Artist", 1000, 2020, "alt rock", 180
    )

    results = recommend_songs(
        selected, [selected, different, similar]
    )

    assert len(results) == 2
    assert results[0][0] is similar
    assert results[0][1] == 95
    assert results[1][0] is different
    assert results[1][1] == 0


def test_load_empty_csv(tmp_path: Path) -> None:
    """Check that an empty dataset returns no songs."""
    path = tmp_path / "empty.csv"
    path.write_text(
        "song_title,artist,total_streams_billions,"
        "release_year,primary_genre,bpm\n",
        encoding="utf-8",
    )

    assert load_songs(path) == []


def test_main_output(capsys) -> None:
    """Check that the program prints recommendations."""
    main()
    output = capsys.readouterr().out

    assert "SPOTIFY SONG RECOMMENDER" in output
    assert "Total songs: 100" in output
    assert "TOP 5 RECOMMENDATIONS" in output
    assert "Similarity:" in output

def test_load_us_and_non_us_songs(tmp_path):
    """Check that songs are classified by artist country."""
    csv_path = tmp_path / "songs.csv"

    rows = [
        {
            "song_title": "Song A",
            "artist": "Artist A",
            "total_streams_billions": "2.5",
            "release_year": "2020",
            "primary_genre": "pop",
            "bpm": "120",
            "artist_country": "USA",
        },
        {
            "song_title": "Song B",
            "artist": "Artist B",
            "total_streams_billions": "3.0",
            "release_year": "2019",
            "primary_genre": "pop",
            "bpm": "110",
            "artist_country": "Canada",
        },
    ]

    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    songs = load_songs(csv_path)

    assert len(songs) == 2
    assert type(songs[0]) is Song
    assert isinstance(songs[1], NonUSSong)
    assert songs[0].streams == 2_500_000_000
    assert songs[1].streams == 3_000_000_000


def test_get_non_us_songs():
    """Check that only non-US songs are returned."""
    us_song = Song(
        "US Song", "Artist", 1000, 2020, "pop", 100
    )

    canada_song = NonUSSong(
        "Canadian Song", "Artist", 1000, 2020,
        "pop", 100, "Canada"
    )

    songs = [us_song, canada_song]

    result = get_non_us_songs(songs)

    assert len(result) == 1
    assert result[0] is canada_song


def test_recommend_songs_limit():
    """Check that recommendation count respects the limit."""
    selected = Song("A", "Artist", 1000, 2020, "pop", 100)
    other = Song("B", "Artist", 1000, 2020, "pop", 110)

    assert len(recommend_songs(selected, [selected, other], 1)) == 1
    assert recommend_songs(selected, [selected, other], 0) == []

    with pytest.raises(ValueError):
        recommend_songs(selected, [selected, other], -1)

