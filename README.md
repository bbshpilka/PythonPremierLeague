# Premier League EDA

Exploratory Data Analysis of Premier League match results across seasons 2018/19 through 2023/24.

## Dataset

The dataset contains ~2,280 match records with columns:

| Column | Description |
|--------|-------------|
| Season | e.g. 2023/24 |
| Date | Match date |
| HomeTeam / AwayTeam | Club names |
| HomeGoals / AwayGoals | Goals scored |
| Result | H (home win), D (draw), A (away win) |
| Referee | Match referee |
| Matchday | Matchday number (1–38) |
| HomeScorers / AwayScorers | Comma-separated scorer names |
| HomeGoalTimes / AwayGoalTimes | Comma-separated goal minutes |

## Analysis Sections

1. **Data Loading & Overview** — shape, dtypes, summary statistics
2. **Data Cleaning** — missing values, duplicates, type parsing
3. **Season Summary** — matches, goals, home vs away wins per season
4. **Team Analysis** — wins/draws/losses, points table
5. **Top Goal Scorers** — top 15 scorers bar chart, breakdown by season
6. **Home Advantage** — home vs away win percentages
7. **Goal Distribution** — goals per match histogram, scoreline heatmap
8. **Goal Timing Analysis** — goals by minute, 15-min intervals, cumulative plot
9. **Visualizations Summary** — combined 3x3 dashboard

## Getting Started

```bash
# Install dependencies
pip install -r requirements.txt

# Generate the dataset
python generate_data.py

# Launch the notebook
jupyter notebook notebooks/eda.ipynb
```

## Project Structure

```
├── data/
│   └── premier_league_results.csv
├── notebooks/
│   └── eda.ipynb
├── generate_data.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Tech Stack

- Python 3
- Pandas, NumPy
- Matplotlib, Seaborn
- Jupyter Notebook
