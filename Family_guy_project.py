# ==================================================
# Who Is Family Guy?
# Exploring IMDb Ratings, Viewership, Writers, and Weather
#
# Author: Mahdis Jafari
# Institution: UiT The Arctic University of Norway
# Course: HEL-8048 - Data Visualization in Python
# Year: 2026
#
# Description:
# This project uses Python to investigate IMDb ratings,
# television viewership, writing credits, and historical
# weather data for the animated series Family Guy.
#
# Repository:
# https://github.com/mja112/Family-Guy-Project
# ==================================================

# Libraries used in this project
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns
import numpy as np
import requests

# Find the folder containing this Python script
project_folder = Path(__file__).resolve().parent
# Create a folder where the figures will be saved
figures_folder = project_folder / "figures"
figures_folder.mkdir(exist_ok=True)

# Load the Family Guy dataset from that folder
df = pd.read_csv(project_folder / "Family Guy Dataset.csv")
#investigate data:
print(df.columns)


# ==================================================
# Data cleaning
# ==================================================
def tweak_df(df):
    """
    Clean the Family Guy dataset by renaming columns
    and converting episode air dates into datetime values.
    """
    return (
        df
        .rename(columns={
            "Written by": "writer",
            "Title of the Episode": "title"
        })
        .assign(
            air_date=lambda x: pd.to_datetime(
                x["Original Air Date"].str.extract(
                    r"([A-Za-z]+ \d{1,2}, \d{4})"
                )[0],
                format="%B %d, %Y",
                errors="coerce"
            )
        )
    )

# Apply the cleaning function
df = tweak_df(df)

# Check the results
print(df[["title", "Original Air Date", "air_date"]].head())
print("Missing dates:", df["air_date"].isna().sum())


# ==================================================
# Research Question 1: A Lasting Hit or Past Its Prime?
# How have average IMDb ratings changed across seasons?
# ==================================================

# Calculate average IMDb rating and standard deviation for each season
season_stats = (
    df.groupby("Season")["IMDb Rating"]
    .agg(["mean", "std"])
    .reset_index()
)

# Check the calculations
print(season_stats)

# Create the graph
plt.figure(figsize=(11, 6))

# Draw the line showing average IMDb ratings
plt.plot(
    season_stats["Season"],
    season_stats["mean"],
    marker="o",
    color="red",
    label="Average IMDb rating"
)

# Add the shaded area showing standard deviation
plt.fill_between(
    season_stats["Season"].to_numpy(),
    (season_stats["mean"] - season_stats["std"]).to_numpy(),
    (season_stats["mean"] + season_stats["std"]).to_numpy(),
    color="purple",
    alpha=0.2,
    label="± 1 standard deviation"
)

# Add labels
plt.title("A Lasting Hit or Past Its Prime? Family Guy IMDb Ratings")
plt.xlabel("Season")
plt.ylabel("IMDb Rating")
plt.xticks(season_stats["Season"][::2])
plt.legend()
plt.grid(axis="y", alpha=0.3)

# Display the graph
plt.tight_layout()
plt.savefig(figures_folder / "imdb_ratings_by_season.png",
            dpi=300, bbox_inches="tight")
plt.show()

# ==================================================
# Research Question 2: A Crowd-Pleaser?
# Relationship between average US viewership
# and average IMDb ratings across seasons
# ==================================================

# Keep episodes with both viewership and IMDb ratings
complete_episodes = df.dropna(
    subset=["U.S. Viewers (Millions)", "IMDb Rating"]
)

# Calculate average viewers and IMDb ratings for each season
season_averages = (
    complete_episodes.groupby("Season")
    .agg(
        average_viewers=("U.S. Viewers (Millions)", "mean"),
        average_imdb=("IMDb Rating", "mean")
    )
    .reset_index()
)


# Check our new table
print(season_averages)

# Create the scatter plot
plt.figure(figsize=(10, 6))

scatter = plt.scatter(
    season_averages["average_viewers"],
    season_averages["average_imdb"],
    c=season_averages["Season"],
    cmap="viridis_r",
    s=100,
    alpha=0.9
)

# Add a line showing the overall relationship
x = season_averages["average_viewers"]
y = season_averages["average_imdb"]

z = np.polyfit(x, y, 1)
p = np.poly1d(z)

x_line = np.linspace(x.min(), x.max(), 100)
plt.plot(x_line, p(x_line),
         color="red", label="Trend line")

# Add season colorbar
cbar = plt.colorbar(scatter)
cbar.set_ticks(range(1, 22, 2))
cbar.set_label("Season (darker = later seasons)")

# Titles and labels
plt.title("A Crowd-Pleaser? Season Averages")
plt.xlabel("Average US Viewers (Millions)")
plt.ylabel("Average IMDb Rating")

plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(figures_folder / "viewership_vs_ratings.png",
            dpi=300, bbox_inches="tight")
plt.show()


season_correlation = season_averages[
    "average_viewers"
].corr(season_averages["average_imdb"])

print("Correlation between season averages:",
      round(season_correlation, 3))


# ==================================================
# Research Question 3: Who Is Family Guy?
# Which writing credits have the highest IMDb ratings?
# ==================================================

# 1. Calculate episode counts and average IMDb ratings
writer_stats = (
    df.groupby("writer")["IMDb Rating"]
    .agg(episodes="count", average_rating="mean")
)

# 2. Keep writing credits with at least 10 rated episodes
#    and select the 10 highest averages
top_writers = (
    writer_stats[writer_stats["episodes"] >= 10]
    .sort_values("average_rating", ascending=False)
    .head(10)
)

print(top_writers)

# 3. Find the episodes belonging to these writing credits
writer_episodes = df[df["writer"].isin(top_writers.index)]

# 4. Create pink shades based on average IMDb ratings
pink_cmap = sns.light_palette("deeppink", as_cmap=True)

norm = mpl.colors.Normalize(
    vmin=top_writers["average_rating"].min(),
    vmax=top_writers["average_rating"].max()
)

writer_colors = {
    writer: pink_cmap(norm(rating))
    for writer, rating in top_writers["average_rating"].items()
}

# 5. Create the box plot
fig, ax = plt.subplots(figsize=(12, 7))

sns.boxplot(
    data=writer_episodes,
    x="IMDb Rating",
    y="writer",
    order=top_writers.index,
    hue="writer",
    palette=writer_colors,
    legend=False,
    ax=ax
)

# 6. Add a pink color spectrum on the right
colorbar = fig.colorbar(
    mpl.cm.ScalarMappable(norm=norm, cmap=pink_cmap),
    ax=ax,
    pad=0.02
)

colorbar.set_label("Average IMDb rating (darker = higher)")

# 7. Add titles and labels
ax.set_title("Who Is Family Guy? IMDb Ratings by Writer")
ax.set_xlabel("Episode IMDb Rating")
ax.set_ylabel("Writer")
ax.grid(axis="x", alpha=0.2)

plt.tight_layout()
fig.savefig(figures_folder / "writer_ratings.png",
            dpi=300, bbox_inches="tight")
plt.show()


# ==================================================
# Research Question 4: Cloudy With a Chance of Bad Ratings?
# Is cloud coverage associated with IMDb ratings?
# ==================================================

# 1. Retrieve historical cloud coverage from Open-Meteo
# Providence, Rhode Island, is used as a proxy for Quahog.

url = "https://archive-api.open-meteo.com/v1/archive"

params = {
    "latitude": 41.824,
    "longitude": -71.412,
    "start_date": df["air_date"].min().strftime("%Y-%m-%d"),
    "end_date": df["air_date"].max().strftime("%Y-%m-%d"),
    "daily": "cloud_cover_mean",
    "timezone": "America/New_York"
}

response = requests.get(url, params=params, timeout=60)
response.raise_for_status()
data = response.json()

# 2. Convert the weather data into a Pandas DataFrame
weather = pd.DataFrame({
    "time": data["daily"]["time"],
    "cloud_cover_mean": data["daily"]["cloud_cover_mean"]
})

weather["time"] = pd.to_datetime(weather["time"])

# 3. Match weather data to episodes using their air dates
df = df.merge(
    weather,
    left_on="air_date",
    right_on="time",
    how="left"
)

# 4. Keep episodes with both IMDb ratings and weather data
weather_data = df.dropna(
    subset=["cloud_cover_mean", "IMDb Rating"]
).copy()

# 5. Calculate the Pearson correlation
weather_correlation = weather_data["cloud_cover_mean"].corr(
    weather_data["IMDb Rating"]
)

print("Cloud coverage vs IMDb rating:")
print("Pearson r =", round(weather_correlation, 3))
print("Episodes analyzed:", len(weather_data))

# 6. Create a scatter plot with a linear trend line
fig, ax = plt.subplots(figsize=(10, 6))

sns.regplot(
    data=weather_data,
    x="cloud_cover_mean",
    y="IMDb Rating",
    scatter_kws={
        "color": "purple",
        "alpha": 0.35,
        "s": 30
    },
    line_kws={
        "color": "red",
        "linewidth": 2
    },
    ci=None,
    ax=ax
)

# 7. Add the correlation coefficient to the graph
ax.text(
    0.03, 0.95,
    f"Pearson r = {weather_correlation:.2f}",
    transform=ax.transAxes,
    fontsize=11,
    va="top",
    bbox=dict(facecolor="white", alpha=0.8, edgecolor="none")
)

# 8. Add title, labels, and grid
ax.set_title("Cloudy With a Chance of Bad Ratings?")
ax.set_xlabel("Cloud Coverage (%)")
ax.set_ylabel("IMDb Rating")
ax.set_xlim(0, 100)
ax.grid(alpha=0.2)

plt.tight_layout()
fig.savefig(figures_folder / "cloud_cover_vs_ratings.png",
            dpi=300, bbox_inches="tight")
plt.show()


