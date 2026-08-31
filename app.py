from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parent
movies = pd.read_csv(ROOT / "data/movies.csv")
users = pd.read_csv(ROOT / "data/users.csv")
ratings = pd.read_csv(ROOT / "data/ratings.csv", parse_dates=["rating_date"])
watch = pd.read_csv(ROOT / "data/watch_events.csv")

st.set_page_config(page_title="StreamPulse", page_icon="📺", layout="wide")
st.title("📺 StreamPulse — Streaming Content Intelligence")
st.caption("Analytics dashboard for content popularity, ratings, engagement and user segments.")

# KPIs
c1,c2,c3,c4 = st.columns(4)
c1.metric("Movies", f"{len(movies):,}")
c2.metric("Users", f"{len(users):,}")
c3.metric("Ratings", f"{len(ratings):,}")
c4.metric("Avg. Rating", f"{ratings.rating.mean():.2f}/5")

st.divider()

# Filters
st.sidebar.header("Filters")
selected_segments = st.sidebar.multiselect(
    "User segment", users["segment"].unique().tolist(),
    default=users["segment"].unique().tolist()
)
selected_genres = st.sidebar.multiselect(
    "Genre", sorted({g for x in movies.genres for g in x.split("|")}),
    default=[]
)

filtered_users = users[users.segment.isin(selected_segments)]
filtered_ratings = ratings[ratings.user_id.isin(filtered_users.user_id)]
filtered_movies = movies.copy()
if selected_genres:
    mask = filtered_movies.genres.apply(lambda x: any(g in x.split("|") for g in selected_genres))
    filtered_movies = filtered_movies[mask]
    filtered_ratings = filtered_ratings[filtered_ratings.movie_id.isin(filtered_movies.movie_id)]

movie_perf = (
    filtered_ratings.merge(filtered_movies, on="movie_id")
    .groupby(["movie_id","title"], as_index=False)
    .agg(avg_rating=("rating","mean"), unique_users=("user_id","nunique"), rating_count=("rating","count"))
)
movie_perf["avg_rating"] = movie_perf.avg_rating.round(2)

left,right = st.columns(2)

with left:
    st.subheader("Top Movies by Unique Users")
    top = movie_perf.sort_values("unique_users", ascending=False).head(10)
    fig = px.bar(top.sort_values("unique_users"), x="unique_users", y="title", orientation="h",
                 labels={"unique_users":"Unique Users","title":"Movie"})
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Rating vs Popularity")
    fig = px.scatter(
        movie_perf, x="avg_rating", y="unique_users", size="rating_count",
        hover_name="title", labels={"avg_rating":"Average Rating","unique_users":"Unique Users"},
        title="Does high rating always mean high popularity?"
    )
    fig.add_hline(y=movie_perf.unique_users.mean(), line_dash="dash")
    fig.add_vline(x=movie_perf.avg_rating.mean(), line_dash="dash")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Rating Distribution")
fig = px.histogram(filtered_ratings, x="rating", nbins=10, title="How users rate content")
st.plotly_chart(fig, use_container_width=True)

# Segment engagement
segment = (
    filtered_users.merge(filtered_ratings, on="user_id", how="left")
    .merge(watch[["user_id","movie_id","minutes_watched","completed"]],
           on=["user_id","movie_id"], how="left")
    .groupby("segment", as_index=False)
    .agg(
        users=("user_id","nunique"),
        ratings=("rating","count"),
        avg_minutes=("minutes_watched","mean"),
        completion_rate=("completed","mean")
    )
)
segment["completion_rate"] = segment.completion_rate * 100

st.subheader("User Segment Engagement")
fig = px.bar(segment, x="segment", y="avg_minutes",
             labels={"avg_minutes":"Average Minutes Watched","segment":"Segment"},
             text_auto=".1f")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Business Takeaways")
if len(movie_perf):
    top_movie = movie_perf.sort_values("unique_users", ascending=False).iloc[0]
    high_rated = movie_perf.sort_values("avg_rating", ascending=False).iloc[0]
    st.markdown(f"""
- **Popularity leader:** **{top_movie.title}** attracts **{int(top_movie.unique_users):,} unique users** in the filtered view.
- **Highest-rated title:** **{high_rated.title}** has an average rating of **{high_rated.avg_rating:.2f}/5**.
- **Key insight:** rating and popularity measure different things; a niche movie can score highly while reaching fewer users.
- **Product implication:** combine reach, rating, watch time and completion instead of using rating alone to rank content.
""")
else:
    st.info("No movies match the selected filters.")
