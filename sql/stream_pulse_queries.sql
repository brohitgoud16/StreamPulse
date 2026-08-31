-- StreamPulse: core business queries
-- Designed for PostgreSQL / DuckDB / SQLite with minor date-function adjustments.

-- 1. Overall content performance
SELECT
    m.movie_id,
    m.title,
    m.genres,
    COUNT(r.rating) AS rating_count,
    ROUND(AVG(r.rating), 2) AS avg_rating,
    COUNT(DISTINCT r.user_id) AS unique_users,
    ROUND(AVG(w.minutes_watched), 1) AS avg_minutes_watched,
    ROUND(100.0 * AVG(w.completed), 1) AS completion_rate_pct
FROM movies m
LEFT JOIN ratings r ON m.movie_id = r.movie_id
LEFT JOIN watch_events w
    ON r.user_id = w.user_id AND r.movie_id = w.movie_id
GROUP BY m.movie_id, m.title, m.genres
ORDER BY unique_users DESC;

-- 2. High rating vs high popularity
WITH movie_metrics AS (
    SELECT
        m.movie_id,
        m.title,
        AVG(r.rating) AS avg_rating,
        COUNT(DISTINCT r.user_id) AS unique_users
    FROM movies m
    JOIN ratings r ON m.movie_id = r.movie_id
    GROUP BY m.movie_id, m.title
)
SELECT
    title,
    ROUND(avg_rating, 2) AS avg_rating,
    unique_users,
    CASE
        WHEN avg_rating >= 4 AND unique_users >= (SELECT AVG(unique_users) FROM movie_metrics)
            THEN 'High Rating / High Popularity'
        WHEN avg_rating >= 4 THEN 'High Rating / Lower Popularity'
        WHEN unique_users >= (SELECT AVG(unique_users) FROM movie_metrics)
            THEN 'Lower Rating / High Popularity'
        ELSE 'Lower Rating / Lower Popularity'
    END AS performance_bucket
FROM movie_metrics
ORDER BY unique_users DESC;

-- 3. Genre performance (explode genres in PostgreSQL using regexp_split_to_table)
-- For SQLite/DuckDB, adapt the genre-splitting syntax.
WITH genre_ratings AS (
    SELECT
        TRIM(g.genre) AS genre,
        r.rating,
        r.user_id,
        w.minutes_watched,
        w.completed
    FROM ratings r
    JOIN movies m ON r.movie_id = m.movie_id
    JOIN watch_events w ON r.user_id = w.user_id AND r.movie_id = w.movie_id
    CROSS JOIN LATERAL regexp_split_to_table(m.genres, '\|') AS g(genre)
)
SELECT
    genre,
    COUNT(*) AS rating_count,
    ROUND(AVG(rating), 2) AS avg_rating,
    COUNT(DISTINCT user_id) AS unique_users,
    ROUND(AVG(minutes_watched), 1) AS avg_minutes_watched,
    ROUND(100.0 * AVG(completed), 1) AS completion_rate_pct
FROM genre_ratings
GROUP BY genre
HAVING COUNT(*) >= 100
ORDER BY avg_rating DESC;

-- 4. Most engaged user segments
SELECT
    u.segment,
    COUNT(DISTINCT u.user_id) AS users,
    COUNT(r.rating) AS ratings,
    ROUND(AVG(r.rating), 2) AS avg_rating_given,
    ROUND(AVG(w.minutes_watched), 1) AS avg_minutes_watched,
    ROUND(100.0 * AVG(w.completed), 1) AS completion_rate_pct
FROM users u
LEFT JOIN ratings r ON u.user_id = r.user_id
LEFT JOIN watch_events w ON r.user_id = w.user_id AND r.movie_id = w.movie_id
GROUP BY u.segment
ORDER BY avg_minutes_watched DESC;

-- 5. Monthly engagement trend
SELECT
    strftime('%Y-%m', rating_date) AS month,
    COUNT(*) AS ratings,
    COUNT(DISTINCT user_id) AS active_users,
    ROUND(AVG(rating), 2) AS avg_rating
FROM ratings
GROUP BY strftime('%Y-%m', rating_date)
ORDER BY month;

-- 6. Top 20 movies using a balanced popularity score
WITH metrics AS (
    SELECT
        m.movie_id,
        m.title,
        AVG(r.rating) AS avg_rating,
        COUNT(DISTINCT r.user_id) AS unique_users
    FROM movies m
    JOIN ratings r ON m.movie_id = r.movie_id
    GROUP BY m.movie_id, m.title
),
scored AS (
    SELECT *,
        (0.6 * unique_users / MAX(unique_users) OVER()) +
        (0.4 * avg_rating / 5.0) AS popularity_score
    FROM metrics
)
SELECT
    title,
    ROUND(avg_rating, 2) AS avg_rating,
    unique_users,
    ROUND(popularity_score, 3) AS popularity_score
FROM scored
ORDER BY popularity_score DESC
LIMIT 20;
