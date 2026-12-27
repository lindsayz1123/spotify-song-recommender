# CS2100 Project

> [!CAUTION]
> Make sure the name of this repository / directory has your GitHub username in it. Otherwise, you will not be able to submit any work. You can find the repository with your GitHub username through Pawtograder.


Please use this repo for your CS 2100 Project.

Just like we do in the weekly assignments, you should put your source code in the `src` directory and your tests in the `tests` directory. You should put data and other resources in the `res` directory. You should create markdown files (like this README.md file) for things like stakeholder-value matrices.

The autograder only assigns points for passing the style and MyPy linters. The rest of the points come from discussing your project during your project check-in.

# Spotify Song Recomender

## Project Overview

The Spotify Song Recommender is a Python application that helps users discover new songs based on their music preferences. Using a dataset of Spotify's 100 most-streamed songs, the application will recommend ongs with similar musical characteristics.

Users will be able to select a song they enjoy, and the application will compare its characteristics with other songs in the dataset to recommend the most similar tracks.

## Dataset

The project uses the 'spotify_alltime_top100_songs.csv' dataset, which contains information about 100 popular Spotify songs.

## Project Check-in #2: Song Class

The 'Song' class represents an individual song from the Spotify dataset.

Each song currently has the following attribbutes:
-'title'
-'artist'
-'streams'
-'release_year'
-'genre'
-'bpm'

The class also includes methods to:
- Return a song's title and artist
- Determine whether a song has a BPM greater than 120
- Determine whether a song was released before 2000
- Calculate the age of a song
- Compare the total streams of two songs

The class is implemented in 'src/song.py', with tests in 'tests/test_song.py'.

## Stakeholder-Value Matrix

The Spotify Song Recommender is designed to provide value to different users who want to discover, organize, or study music.

| Stakeholders | Privacy | Personalization | Accessibility | Transparency | Efficiency |
|---|---|---|---|---|---|
| Users | Keep music preferences private | Receive recommendation that is based on their preferences | Easy to use | Explain why songs are recommended | Spend less time searching for music |
| Software Developers | Protect user data | Develop customizable recommendations | Design a user-friendly interface | Explain recommendation logic | Optmize processing speed |
| Music Artists | Protect personal preferences | Find songs similar to their style | Easy to use | Understand song similarities | CResearch comparable music faster |
| Music Production Companies | Protect proprietary research | Identify songs matching wanted styles | Access organzied music data | Understand how songs are ranked | Compare popular songs efficienty |
| Government | Support data privacy compliance | Ensure personalization respects user choice | Promote equitable access | Encourage understandable data practices | Simplify compliance reviews |

## UML Diagram
```mermaid
classDiagram
    direction TB

    class Song {
        +str title
        +str artist
        +int streams
        +int release_year
        +str genre
        +int bpm
        +age int
        +tempo_category str
        +__str__() str
        +is_fast_song() bool
        +is_old_song() bool
        +get_song_age(current_year) int
        +is_genre(genre) bool
        +compare_streams(other_song) int
    }

    class PopularSong {
        +popularity_level str
    }

    class RecommendedSong {
        +similarity_score(other_song) float
    }

    class NonUSSong {
        +str artist_country
        +is_non_us bool
        +__str__() str
    }

    Song <|-- PopularSong
    Song <|-- RecommendedSong
    Song <|-- NonUSSong
```