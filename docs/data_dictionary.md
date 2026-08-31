# Data Dictionary

## movies.csv
- movie_id: unique movie identifier
- title: movie title
- release_year: release year
- genres: one or two pipe-separated genres

## users.csv
- user_id: unique user identifier
- age: synthetic user age
- segment: Casual / Regular / Power

## ratings.csv
- user_id: rating author
- movie_id: rated movie
- rating: 0.5 to 5.0 rating
- rating_date: rating date

## watch_events.csv
- user_id: viewer
- movie_id: watched movie
- minutes_watched: synthetic watch duration
- completed: 1 if the session was completed, otherwise 0
