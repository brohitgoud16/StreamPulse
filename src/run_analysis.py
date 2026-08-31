from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
movies = pd.read_csv(ROOT / "data/movies.csv")
users = pd.read_csv(ROOT / "data/users.csv")
ratings = pd.read_csv(ROOT / "data/ratings.csv", parse_dates=["rating_date"])
watch = pd.read_csv(ROOT / "data/watch_events.csv")

movie_metrics = (
    ratings.merge(movies, on="movie_id")
    .merge(watch[["user_id","movie_id","minutes_watched","completed"]],
           on=["user_id","movie_id"], how="left")
    .groupby(["movie_id","title","genres"], as_index=False)
    .agg(
        avg_rating=("rating","mean"),
        rating_count=("rating","count"),
        unique_users=("user_id","nunique"),
        avg_minutes_watched=("minutes_watched","mean"),
        completion_rate=("completed","mean")
    )
)
movie_metrics["popularity_score"] = (
    0.6 * movie_metrics["unique_users"] / movie_metrics["unique_users"].max()
    + 0.4 * movie_metrics["avg_rating"] / 5
)
movie_metrics["avg_rating"] = movie_metrics["avg_rating"].round(2)
movie_metrics["avg_minutes_watched"] = movie_metrics["avg_minutes_watched"].round(1)
movie_metrics["completion_rate"] = (movie_metrics["completion_rate"] * 100).round(1)

genre = movies.assign(genre=movies["genres"].str.split("|")).explode("genre")
genre_metrics = (
    ratings.merge(genre[["movie_id","genre"]], on="movie_id")
    .merge(watch[["user_id","movie_id","minutes_watched","completed"]],
           on=["user_id","movie_id"], how="left")
    .groupby("genre", as_index=False)
    .agg(
        avg_rating=("rating","mean"),
        rating_count=("rating","count"),
        unique_users=("user_id","nunique"),
        avg_minutes_watched=("minutes_watched","mean"),
        completion_rate=("completed","mean")
    )
)
genre_metrics["avg_rating"] = genre_metrics["avg_rating"].round(2)
genre_metrics["avg_minutes_watched"] = genre_metrics["avg_minutes_watched"].round(1)
genre_metrics["completion_rate"] = (genre_metrics["completion_rate"] * 100).round(1)

segment_metrics = (
    users.merge(ratings, on="user_id", how="left")
    .merge(watch[["user_id","movie_id","minutes_watched","completed"]],
           on=["user_id","movie_id"], how="left")
    .groupby("segment", as_index=False)
    .agg(
        users=("user_id","nunique"),
        ratings=("rating","count"),
        avg_rating=("rating","mean"),
        avg_minutes_watched=("minutes_watched","mean"),
        completion_rate=("completed","mean")
    )
)
segment_metrics["avg_rating"] = segment_metrics["avg_rating"].round(2)
segment_metrics["avg_minutes_watched"] = segment_metrics["avg_minutes_watched"].round(1)
segment_metrics["completion_rate"] = (segment_metrics["completion_rate"] * 100).round(1)

out = ROOT / "data/analytics_output"
out.mkdir(exist_ok=True)
movie_metrics.to_csv(out/"movie_metrics.csv", index=False)
genre_metrics.to_csv(out/"genre_metrics.csv", index=False)
segment_metrics.to_csv(out/"segment_metrics.csv", index=False)

print("Analytics complete.")
print("\nTop 10 movies by popularity score:")
print(movie_metrics.sort_values("popularity_score", ascending=False)[
    ["title","avg_rating","unique_users","popularity_score"]
].head(10).to_string(index=False))
