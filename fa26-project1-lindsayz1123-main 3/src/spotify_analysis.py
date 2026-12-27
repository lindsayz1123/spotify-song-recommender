"""
Analyze Spotify's 100 most streamed songs.

This file analzyes numerical and categorical variables,
examines relationships between song characteristics, and
interprets aptterns in streaming popularity.

The analysis includes descriptive statistics, missing values, 
correlations, group comparisons, and visualizations.
"""

import pandas as pd
import matplotlib.pyplot as plt

def load_data(filename: str) -> pd.DataFrame:
    """
    Load the Spotify dataset from a CSV file.

    Args:
        filename (str): Path to the Spotify CSV file,

    Returns:
        pd.DataFrame: A DataFrame contianing the song data.
    """

    return pd.read_csv(filename)

def analyze_missing_values(df: pd.Data) -> None:
    """Calculate the number and percentage of missing values"""
    print("\nMISSING VALUES")
    print("\nNumber of missing values:")
    print(df.isnull().sum())
    print("\nPercentage of missing values:")
    print(df.isnull().mean() * 100)

def analyze_numerical(df:pd.DataFrame) -> None:
    """Calculate statistics for each numerical variable."""

    numerical_columns = [
        "alltime_rank",
        "total_streams_billions",
        "bpm",
        "release_year",
        "danceability",
        "energy",
        "valence",
        "acousticness"
    ]

    print("\nNUMERICAL VARIABLES")

    for column in numerical_columns:
        print("\nVariable:", column)
        print("Mean:", df[column].mean())
        print("Median:", df[column].median())
        print("Variance:", df[column].var())
        print("Standard Deviation:", df[column].std())
        print("Minimum:", df[column].min())
        print("Maximum:", df[column].max())
        print("Missing Percentage:", df[column].isnull().mean() * 100)

def analyze_categorical(df: pd.DataFrame) -> None:
    """Calculate the frequencies and percentages of categorical variables."""

    categorical_columns = [
        "song_title",
        "artist",
        "primary_genre",
        "artist_country",
        "explicit",
        "dataset_part"
    ]

    print("\nCATEGORICAL VARIABLES")

    for column in categorical_columns:
        print("\nVariable:", column)

        print("\nFrequency:")
        print(df[column].value_counts(dropna=False))

        print("\nPercentage:")
        print(
            df[column].value_counts(
                normalize=True,
                dropna=False
            ) * 100
        )

def analyze_correlations(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate correlations between numerical song characteristics."""

    numerical_columns = [
        "total_streams_billions",
        "bpm",
        "release_year",
        "danceability",
        "energy",
        "valence",
        "acousticness"
    ]

    correlation = df[numerical_columns].corr()

    print("\nCORRELATIONS BETWEEN VARIABLES")
    print(correlation)

    print("\nCorrelation with Total Streams:")
    print(correlation["total_streams_billions"])

    return correlation

def compare_groups(df: pd.DataFrame) -> None:
    """Compare average streaming popularity across different groups"""
    print("\nGROUP COMPARISONS")

    print("\nAverage Streams by Genre:")
    print(
        df.groupby("primary_genre")[
            "total_streams_billions"
        ].mean().sort_values(ascending=False)
    )

    print("\nAverage Streams by Artist Country:")
    print(
        df.groupby("artist_country")[
            "total_streams_billions"
        ].mean().sort_values(ascending=False)
    )

    print("\nAverage Streams by Explicit Status:")
    print(
        df.groupby("explicit")[
            "total_streams_billions"
        ].mean()
    )

    print("\nAverage Streams by Release Year:")
    print(
        df.groupby("release_year")[
            "total_streams_billions"
        ].mean()
    )

def plot_numerical(df: pd.DataFrame) -> None:
    """Create histograms showing the distribution of numerical variables."""

    numerical_columns = [
        "total_streams_billions",
        "bpm",
        "release_year",
        "danceability",
        "energy",
        "valence",
        "acousticness"
    ]

    for column in numerical_columns:
        plt.figure(figsize=(7, 5))

        plt.hist(df[column].dropna(), bins=10, edgecolor="black")

        plt.xlabel(column)
        plt.ylabel("Number of Songs")
        plt.title("Distribution of " + column)

        plt.tight_layout()
        plt.show()

def plot_categorical(df: pd.DataFrame) -> None:
    """Create bar charts showing categorical variable distributions."""

    categorical_columns = [
        "primary_genre",
        "artist_country",
        "explicit"
    ]

    for column in categorical_columns:
        counts = df[column].value_counts().head(10)

        plt.figure(figsize=(10, 5))
        plt.bar(counts.index.astype(str), counts.values)
        plt.xlabel(column)
        plt.ylabel("Number of Songs")
        plt.title("Distribution of " + column)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

def plot_relationships(df: pd.DataFrame) -> None:
    """Create scatter plots comparing song characteristics with streams."""
    columns = [
        "danceability",
        "energy",
        "valence",
        "acousticness",
        "bpm",
        "release_year"
    ]

    for column in columns:

        plt.figure(figsize=(7, 5))

        plt.scatter(
            df[column],
            df["total_streams_billions"]
        )

        plt.xlabel(column)
        plt.ylabel("Total Streams (Billions)")
        plt.title(column + " vs Total Streams")

        plt.tight_layout()
        plt.show()

def plot_correlations(correlation: pd.DataFrame) -> None:
    """Create a heatmap showing correlations between numerical variables."""

    columns = correlation.columns

    plt.figure(figsize =(10,7))
    plt.imshow(
        correlation,
        cmap="coolwarm",
        vmin=-1,
        vmax=1
    )

    plt.colorbar(label="Correlation")

    plt.xticks(
        range(len(columns)),
        columns,
        rotation=45,
        ha="right"
    )

    plt.yticks(
        range(len(columns)),
        columns
    )

    for i in range(len(columns)):
        for j in range(len(columns)):

            plt.text(
                j,
                i,
                round(correlation.iloc[i, j], 2),
                ha="center",
                va="center"
            )

    plt.title("Correlation Between Numerical Variables")

    plt.tight_layout()
    plt.show()

def interpret_results( df: pd.DataFrame) -> None:
    """Explain the real-world meaning of patterns in the Spotify data."""

    print("\nREAL-WORLD INTERPRETATIONS")

    # Genre popularity
    genre_counts = df["primary_genre"].value_counts()

    most_common_genre = genre_counts.index[0]
    genre_count = genre_counts.iloc[0]

    print("\n1. Genre Popularity")

    print(
        "The most common genre is",
        most_common_genre,
        "with",
        genre_count,
        "songs."
    )

    print(
        "This shows which genre is most represented "
        "among Spotify's most streamed songs."
    )

    # Danceability and popularity
    danceability_correlation = df["danceability"].corr(
        df["total_streams_billions"]
    )

    print("\n2. Danceability and Popularity")

    print(
        "Correlation:",
        round(danceability_correlation, 3)
    )

    if danceability_correlation > 0.3:

        print(
            "Songs with higher danceability tend to "
            "have more streams."
        )

    elif danceability_correlation < -0.3:

        print(
            "Songs with higher danceability tend to "
            "have fewer streams."
        )

    else:

        print(
            "Danceability has a weak linear relationship "
            "with total streams."
        )

    # Energy and popularity
    energy_correlation = df["energy"].corr(
        df["total_streams_billions"]
    )

    print("\n3. Energy and Popularity")

    print(
        "Correlation:",
        round(energy_correlation, 3)
    )

    if energy_correlation > 0.3:

        print(
            "Higher-energy songs tend to have more streams."
        )

    elif energy_correlation < -0.3:

        print(
            "Higher-energy songs tend to have fewer streams."
        )

    else:

        print(
            "Energy has a weak linear relationship "
            "with total streams."
        )

    # Release year and popularity
    year_correlation = df["release_year"].corr(
        df["total_streams_billions"]
    )

    print("\n4. Release Year and Popularity")

    print(
        "Correlation:",
        round(year_correlation, 3)
    )

    if year_correlation > 0.3:

        print(
            "Newer songs tend to have more total streams."
        )

    elif year_correlation < -0.3:

        print(
            "Older songs tend to have more total streams."
        )

    else:

        print(
            "Release year has a weak linear relationship "
            "with total streams."
        )

    print(
        "Older songs have had more time to accumulate "
        "streams, so release year may affect comparisons."
    )

    # Explicit and non-explicit songs
    explicit_streams = df.groupby("explicit")[
        "total_streams_billions"
    ].mean()

    print("\n5. Explicit Content and Popularity")

    print(explicit_streams)

    if True in explicit_streams.index and False in explicit_streams.index:

        if explicit_streams[True] > explicit_streams[False]:

            print(
                "Explicit songs have higher average streams "
                "than non-explicit songs."
            )

        elif explicit_streams[True] < explicit_streams[False]:

            print(
                "Non-explicit songs have higher average streams "
                "than explicit songs."
            )

        else:

            print(
                "Explicit and non-explicit songs have "
                "equal average streams."
            )

    # Dataset limitations
    print("\n6. Limitations")

    print(
        "This dataset contains only 100 highly streamed songs."
    )

    print(
        "The findings cannot be generalized to all "
        "songs available on Spotify."
    )

    print(
        "Correlation shows association, not causation."
    )

def main() -> None:
    """Load the Spotify dataset and run the complete analysis"""
    df = pd.read_csv("res/spotify_alltime_top100_songs.csv")

    print("SPOTIFY DATA ANALYSIS")

    print("Number of Songs:", len(df))
    print("Number of Variables:", len(df.columns))

    analyze_missing_values(df)

    analyze_numerical(df)

    analyze_categorical(df)

    correlation = analyze_correlations(df)

    compare_groups(df)

    plot_numerical(df)

    plot_categorical(df)

    plot_relationships(df)

    plot_correlations(correlation)

    interpret_results(df)

    print("\nANALYSIS COMPLETE!")


if __name__ == "__main__":
    main()