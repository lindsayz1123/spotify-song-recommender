"""Main program for the Spotify Song Recommender."""

import csv
from pathlib import Path

from src.song import Song
from src.popular_song import PopularSong
from src.recommended_song import RecommendedSong
from src.non_us_song import NonUSSong
from src.song_collection import SongCollection


DATA_PATH: Path = (
    Path(__file__).resolve().parent.parent
    / "res"
    / "spotify_alltime_top100_songs.csv"
)

US_COUNTRIES: set[str] = {
    "us", "usa", "united states", "united states of america"
}


def load_songs(path: Path = DATA_PATH) -> list[Song]:
    """This function reads Spotify CSV data and creates Song objects."""
    songs: list[Song] = []

    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            title: str = row["song_title"]
            artist: str = row["artist"]
            streams: int = round(
                float(row["total_streams_billions"])
                * 1_000_000_000
            )
            release_year: int = int(row["release_year"])
            genre: str = row["primary_genre"]
            bpm: int = int(row["bpm"])
            country: str = row["artist_country"].strip()

            song: Song

            if country and country.lower() not in US_COUNTRIES:
                song = NonUSSong(
                    title,
                    artist,
                    streams,
                    release_year,
                    genre,
                    bpm,
                    country,
                )
            else:
                song = Song(
                    title,
                    artist,
                    streams,
                    release_year,
                    genre,
                    bpm,
                )

            songs.append(song)

    return songs


def recommend_songs(
    selected: Song,
    songs: list[Song],
    limit: int = 5,
) -> list[tuple[Song, float]]:
    """This function returns the most similar songs to the selected song."""
    if limit < 0:
        raise ValueError("Limit cannot be negative.")

    recommender: RecommendedSong = RecommendedSong.from_song(selected)

    results: list[tuple[Song, float]] = []

    for song in songs:
        if song is not selected:
            score: float = recommender.similarity_score(song)
            results.append((song, score))

    results.sort(key=lambda item: item[1], reverse=True)

    return results[:limit]


def get_non_us_songs(songs: list[Song]) -> list[NonUSSong]:
    """This function returns songs by artists from outside the US."""
    return [
        song
        for song in songs
        if isinstance(song, NonUSSong) and song.is_non_us
    ]


def main() -> None:
    """This function loads songs and displays popularity, rankings,
    recommendations, and non-US artist songs.
    """
    songs: list[Song] = load_songs()

    if not songs:
        print("No songs found.")
        return

    collection: SongCollection = SongCollection(songs)
    ranked: list[Song] = sorted(collection, reverse=True)
    selected: Song = ranked[0]

    popular: PopularSong = PopularSong.from_song(selected)

    print("SPOTIFY SONG RECOMMENDER")
    print("=" * 40)

    print(f"Total songs: {len(songs)}")
    print(f"Selected song: {selected}")
    print(f"Popularity: {popular.popularity_level}")
    print(f"Tempo: {selected.tempo_category}")
    print(f"Age: {selected.age} years")

    age_in_2030: int = Song.calculate_age(
        selected.release_year, 2030
    )
    print(f"Age in 2030: {age_in_2030} years")

    print("\nTOP 5 SONGS BY STREAMS")

    top_songs: SongCollection = SongCollection(ranked[:5])

    for song in top_songs:
        print(f"{song} | Streams: {song.streams:,}")

    print("\nTOP 5 RECOMMENDATIONS")

    recommendations: list[tuple[Song, float]] = recommend_songs(
        selected, songs
    )

    for song, score in recommendations:
        print(f"{song} | Similarity: {score:.1f}/100")

    print("\nNON-US ARTIST SONGS")

    non_us_songs: list[NonUSSong] = get_non_us_songs(songs)

    print(f"Total non-US artist songs: {len(non_us_songs)}")

    for non_us_song in non_us_songs[:5]:
        print(
            f"{non_us_song.title} by {non_us_song.artist} "
            f"| Country: {non_us_song.artist_country}"
        )


if __name__ == "__main__":
    main()