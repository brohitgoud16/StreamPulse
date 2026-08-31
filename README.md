# 📺 StreamPulse — Streaming Content Intelligence

**Portfolio project for Data Analyst / Product Analyst roles**

StreamPulse analyzes streaming-style content data to answer business questions around:
- content popularity
- ratings and rating distributions
- user engagement
- genre performance
- user segments
- watch time and completion
- the relationship between popularity and quality

> **Dataset note:** This portfolio package includes a reproducible MovieLens-style dataset generated for demonstration. The schema is intentionally similar to a real movie/rating analytics workflow. You can replace the CSVs with the official MovieLens dataset later without changing the overall project structure.

## Tech Stack
- Python — data preparation and analytics
- SQL — business analysis queries
- Power BI — recommended BI layer
- Streamlit + Plotly — interactive portfolio dashboard

## Project Structure

```text
StreamPulse/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── movies.csv
│   ├── users.csv
│   ├── ratings.csv
│   └── watch_events.csv
├── sql/
│   └── stream_pulse_queries.sql
├── src/
│   └── run_analysis.py
└── docs/
    ├── power_bi_guide.md
    └── interview_story.md
```

## Quick Start

### 1. Create a virtual environment

Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```

Mac/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install packages

```bash
pip install -r requirements.txt
```

### 3. Run the Python analysis

```bash
python src/run_analysis.py
```

This creates:
`data/analytics_output/`

### 4. Launch the dashboard

```bash
streamlit run app.py
```

## Main Business Questions

### What makes content popular?
Popularity is treated as a combination of **reach + quality**, rather than ratings alone. The project calculates a simple popularity score using unique users and average rating.

### Does high rating always mean high popularity?
No. A title can have a high average rating but a small audience. Conversely, a widely watched title may have a more average rating.

### Which genres perform best?
Compare genres using:
- average rating
- unique users
- average watch time
- completion rate

### Which users are most engaged?
Compare Casual, Regular and Power users using:
- rating activity
- minutes watched
- completion rate

## Suggested Power BI Dashboard Pages

1. **Executive Overview**
   - Total movies
   - Active users
   - Total ratings
   - Average rating
   - Top 10 movies
   - Monthly engagement trend

2. **Content Intelligence**
   - Rating vs popularity scatter plot
   - Genre performance
   - Top/bottom movies
   - Release year analysis

3. **User Engagement**
   - Segment comparison
   - Watch time
   - Completion rate
   - Ratings per user

4. **Content Deep Dive**
   - Movie selector
   - Rating distribution
   - Audience size
   - Engagement metrics

## Portfolio Positioning

On your resume, describe it as:

**StreamPulse — Streaming Content Intelligence Dashboard**
- Analyzed 30K+ user-rating interactions across 500 movies and 1K users to identify content popularity, audience engagement and genre performance.
- Built SQL analysis for popularity, rating distribution, user segmentation and monthly engagement trends.
- Developed an interactive Streamlit/Plotly dashboard with KPI cards, filters, scatter plots and content-performance views.
- Identified the difference between content quality and reach and proposed a balanced popularity score for ranking titles.

## Important Interview Talking Point

Do not say:
> "I just created a dashboard."

Say:
> "I built a content intelligence project where the dashboard was the final layer. I first defined business questions, cleaned and modeled the data, used SQL and Python to calculate content and engagement metrics, and then built the dashboard to communicate the findings."

## How to make this project even stronger

Replace the included demo CSVs with the official MovieLens dataset and document:
1. source and licensing
2. data cleaning decisions
3. schema / data model
4. SQL queries
5. KPI definitions
6. business findings
7. recommendations

That turns the project from a dashboard exercise into a stronger **analytics case study**.
