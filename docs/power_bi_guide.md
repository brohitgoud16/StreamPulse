# Power BI Guide — StreamPulse

## Data Model

Load:
- `movies.csv`
- `users.csv`
- `ratings.csv`
- `watch_events.csv`

Relationships:
- users[user_id] 1 → * ratings[user_id]
- movies[movie_id] 1 → * ratings[movie_id]
- ratings[user_id + movie_id] can be used to align watch_events with ratings

For a production-grade model, create a proper fact table and separate dimension tables.

## Recommended Measures

```DAX
Total Ratings = COUNTROWS(ratings)

Active Users = DISTINCTCOUNT(ratings[user_id])

Average Rating = AVERAGE(ratings[rating])

Average Watch Minutes = AVERAGE(watch_events[minutes_watched])

Completion Rate =
DIVIDE(
    SUM(watch_events[completed]),
    COUNTROWS(watch_events)
)

Ratings per User =
DIVIDE([Total Ratings], [Active Users])
```

## Popularity Score

A simple portfolio-friendly measure:

```DAX
Popularity Score =
0.6 * DIVIDE(
    DISTINCTCOUNT(ratings[user_id]),
    CALCULATE(
        DISTINCTCOUNT(ratings[user_id]),
        ALL(movies)
    )
)
+
0.4 * DIVIDE([Average Rating], 5)
```

Use this as an example rather than claiming it is an industry-standard ranking formula.

## Visuals

### Page 1 — Executive Overview
- KPI cards
- Top 10 movies by unique users
- Monthly active users
- Rating distribution

### Page 2 — Content Intelligence
- Scatter: Average Rating vs Unique Users
- Bar: Genre by Average Rating
- Bar: Genre by Unique Users
- Table: Movie, Rating, Users, Watch Minutes

### Page 3 — User Engagement
- Segment vs watch minutes
- Segment vs completion rate
- Ratings per user
- Active users by month

### Page 4 — Content Deep Dive
Use a movie slicer and show:
- average rating
- unique viewers
- rating count
- average watch time
- completion rate
