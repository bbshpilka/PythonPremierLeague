"""Generate realistic Premier League match results dataset."""
import random
import csv
from datetime import datetime, timedelta

random.seed(42)

TEAMS = [
    "Arsenal", "Aston Villa", "Bournemouth", "Brentford", "Brighton",
    "Burnley", "Chelsea", "Crystal Palace", "Everton", "Fulham",
    "Leeds United", "Leicester City", "Liverpool", "Manchester City",
    "Manchester United", "Newcastle United", "Nottingham Forest",
    "Southampton", "Tottenham Hotspur", "West Ham United",
    "Wolverhampton", "Watford", "Norwich City", "Sheffield United",
]

SEASONS_TEAMS = {
    "2018/19": ["Arsenal", "Bournemouth", "Brighton", "Burnley", "Cardiff City",
                 "Chelsea", "Crystal Palace", "Everton", "Fulham", "Huddersfield Town",
                 "Leicester City", "Liverpool", "Manchester City", "Manchester United",
                 "Newcastle United", "Southampton", "Tottenham Hotspur", "Watford",
                 "West Ham United", "Wolverhampton"],
    "2019/20": ["Arsenal", "Aston Villa", "Bournemouth", "Brighton", "Burnley",
                 "Chelsea", "Crystal Palace", "Everton", "Leicester City", "Liverpool",
                 "Manchester City", "Manchester United", "Newcastle United", "Norwich City",
                 "Sheffield United", "Southampton", "Tottenham Hotspur", "Watford",
                 "West Ham United", "Wolverhampton"],
    "2020/21": ["Arsenal", "Aston Villa", "Brighton", "Burnley", "Chelsea",
                 "Crystal Palace", "Everton", "Fulham", "Leeds United", "Leicester City",
                 "Liverpool", "Manchester City", "Manchester United", "Newcastle United",
                 "Sheffield United", "Southampton", "Tottenham Hotspur", "West Bromwich Albion",
                 "West Ham United", "Wolverhampton"],
    "2021/22": ["Arsenal", "Aston Villa", "Brentford", "Brighton", "Burnley",
                 "Chelsea", "Crystal Palace", "Everton", "Leeds United", "Leicester City",
                 "Liverpool", "Manchester City", "Manchester United", "Newcastle United",
                 "Norwich City", "Southampton", "Tottenham Hotspur", "Watford",
                 "West Ham United", "Wolverhampton"],
    "2022/23": ["Arsenal", "Aston Villa", "Bournemouth", "Brentford", "Brighton",
                 "Chelsea", "Crystal Palace", "Everton", "Fulham", "Leeds United",
                 "Leicester City", "Liverpool", "Manchester City", "Manchester United",
                 "Newcastle United", "Nottingham Forest", "Southampton", "Tottenham Hotspur",
                 "West Ham United", "Wolverhampton"],
    "2023/24": ["Arsenal", "Aston Villa", "Bournemouth", "Brentford", "Brighton",
                 "Burnley", "Chelsea", "Crystal Palace", "Everton", "Fulham",
                 "Liverpool", "Luton Town", "Manchester City", "Manchester United",
                 "Newcastle United", "Nottingham Forest", "Sheffield United", "Tottenham Hotspur",
                 "West Ham United", "Wolverhampton"],
}

TEAM_PLAYERS = {
    "Arsenal": ["Saka", "Odegaard", "Martinelli", "Havertz", "Jesus", "Nketiah", "Trossard", "Rice"],
    "Aston Villa": ["Watkins", "McGinn", "Buendia", "Ings", "Bailey", "Ramsey", "Coutinho", "Diaby"],
    "Bournemouth": ["Solanke", "Billing", "Moore", "Christie", "Tavernier", "Kluivert", "Ouattara", "Semenyo"],
    "Brentford": ["Toney", "Mbeumo", "Wissa", "Janelt", "Henry", "Damsgaard", "Maupay", "Schade"],
    "Brighton": ["March", "Gross", "Mitoma", "Welbeck", "Ferguson", "Enciso", "Pedro", "Adingra"],
    "Burnley": ["Rodriguez", "Barnes", "Wood", "McNeil", "Cornet", "Brownhill", "Weghorst", "Zaroury"],
    "Chelsea": ["Palmer", "Jackson", "Sterling", "Gallagher", "Mudryk", "Nkunku", "Madueke", "Neto"],
    "Crystal Palace": ["Zaha", "Eze", "Olise", "Edouard", "Ayew", "Mateta", "Schlupp", "Hughes"],
    "Everton": ["Calvert-Lewin", "Gray", "McNeil", "Doucoure", "Iwobi", "Beto", "Harrison", "Onana"],
    "Fulham": ["Mitrovic", "Willian", "Wilson", "Pereira", "Muniz", "Jimenez", "Iwobi", "Smith Rowe"],
    "Leeds United": ["Bamford", "Raphinha", "Harrison", "Rodrigo", "James", "Sinisterra", "Summerville", "Gnonto"],
    "Leicester City": ["Vardy", "Maddison", "Barnes", "Tielemans", "Iheanacho", "Daka", "Dewsbury-Hall", "Lookman"],
    "Liverpool": ["Salah", "Jota", "Firmino", "Mane", "Diaz", "Nunez", "Gakpo", "Mac Allister"],
    "Manchester City": ["Haaland", "De Bruyne", "Foden", "Grealish", "Alvarez", "Silva", "Mahrez", "Doku"],
    "Manchester United": ["Rashford", "Fernandes", "Martial", "Sancho", "Antony", "Garnacho", "Hojlund", "McTominay"],
    "Newcastle United": ["Wilson", "Almiron", "Saint-Maximin", "Joelinton", "Isak", "Gordon", "Barnes", "Guimaraes"],
    "Nottingham Forest": ["Johnson", "Gibbs-White", "Awoniyi", "Dennis", "Wood", "Elanga", "Hudson-Odoi", "Murillo"],
    "Southampton": ["Adams", "Ward-Prowse", "Armstrong", "A.Armstrong", "Aribo", "Mara", "Alcaraz", "Dibling"],
    "Tottenham Hotspur": ["Kane", "Son", "Kulusevski", "Richarlison", "Johnson", "Maddison", "Bissouma", "Solanke"],
    "West Ham United": ["Antonio", "Bowen", "Benrahma", "Scamacca", "Paqueta", "Kudus", "Ings", "Summerville"],
    "Wolverhampton": ["Jimenez", "Neto", "Podence", "Hwang", "Nunes", "Cunha", "Guedes", "Sarabia"],
    "Watford": ["Dennis", "King", "Sarr", "Pedro", "Joao Pedro", "Cleverley", "Louza", "Hernandez"],
    "Norwich City": ["Pukki", "Rashica", "Sargent", "Idah", "Cantwell", "Dowell", "Tzolis", "Placheta"],
    "Sheffield United": ["Sharp", "McBurnie", "Brewster", "Ndiaye", "Norwood", "Archer", "Osborn", "Bogle"],
    "Cardiff City": ["Zohore", "Hoilett", "Reid", "Paterson", "Murphy", "Camarasa", "Ward", "Mendez-Laing"],
    "Huddersfield Town": ["Mounie", "Depoitre", "Pritchard", "Mooy", "Billing", "Lowe", "Bacuna", "Grant"],
    "West Bromwich Albion": ["Pereira", "Robinson", "Diagne", "Ahearne-Grant", "Gallagher", "Maitland-Niles", "Phillips", "Bartley"],
    "Luton Town": ["Morris", "Adebayo", "Clark", "Townsend", "Doughty", "Chong", "Ogbene", "Berry"],
}

REFEREES = [
    "Michael Oliver", "Anthony Taylor", "Paul Tierney", "Craig Pawson",
    "Simon Hooper", "Robert Jones", "David Coote", "Andy Madley",
    "Chris Kavanagh", "Stuart Attwell", "Peter Bankes", "Darren England",
    "John Brooks", "Graham Scott", "Thomas Bramall",
]


def weighted_goal_time():
    """Generate a goal time weighted towards end of each half."""
    r = random.random()
    if r < 0.12:
        return random.randint(1, 15)
    elif r < 0.30:
        return random.randint(16, 30)
    elif r < 0.50:
        return random.randint(31, 45)
    elif r < 0.62:
        return random.randint(46, 60)
    elif r < 0.78:
        return random.randint(61, 75)
    else:
        return random.randint(76, 90)


def generate_goals(count, team):
    """Generate scorer names and goal times for a given number of goals."""
    players = TEAM_PLAYERS.get(team, ["Player1", "Player2", "Player3", "Player4"])
    scorers = [random.choice(players) for _ in range(count)]
    times = sorted([weighted_goal_time() for _ in range(count)])
    return scorers, times


def generate_season(season, teams):
    """Generate all matches for a season (each team plays every other home and away)."""
    matches = []
    season_start_year = int(season[:4])
    base_date = datetime(season_start_year, 8, 10)

    fixtures = []
    for home in teams:
        for away in teams:
            if home != away:
                fixtures.append((home, away))

    random.shuffle(fixtures)

    # Assign matchdays: 380 matches, 38 matchdays, 10 per matchday
    for i, (home, away) in enumerate(fixtures):
        matchday = (i // 10) + 1
        days_offset = (matchday - 1) * 7 + random.randint(0, 2)
        match_date = base_date + timedelta(days=days_offset)

        # Goal distribution: Poisson-like via manual weighting
        # Home advantage: home team scores slightly more
        home_goals = max(0, int(random.gauss(1.5, 1.1)))
        away_goals = max(0, int(random.gauss(1.1, 1.0)))
        home_goals = min(home_goals, 7)
        away_goals = min(away_goals, 6)

        if home_goals > away_goals:
            result = "H"
        elif away_goals > home_goals:
            result = "A"
        else:
            result = "D"

        home_scorers, home_times = generate_goals(home_goals, home)
        away_scorers, away_times = generate_goals(away_goals, away)

        matches.append({
            "Season": season,
            "Date": match_date.strftime("%Y-%m-%d"),
            "HomeTeam": home,
            "AwayTeam": away,
            "HomeGoals": home_goals,
            "AwayGoals": away_goals,
            "Result": result,
            "Referee": random.choice(REFEREES),
            "Matchday": matchday,
            "HomeScorers": ", ".join(home_scorers) if home_scorers else "",
            "AwayScorers": ", ".join(away_scorers) if away_scorers else "",
            "HomeGoalTimes": ", ".join(str(t) for t in home_times) if home_times else "",
            "AwayGoalTimes": ", ".join(str(t) for t in away_times) if away_times else "",
        })

    return matches


def main():
    all_matches = []
    for season, teams in SEASONS_TEAMS.items():
        matches = generate_season(season, teams)
        all_matches.extend(matches)
        print(f"Generated {len(matches)} matches for {season}")

    # Sort by date
    all_matches.sort(key=lambda x: x["Date"])

    output_path = "data/premier_league_results.csv"
    fieldnames = [
        "Season", "Date", "HomeTeam", "AwayTeam", "HomeGoals", "AwayGoals",
        "Result", "Referee", "Matchday", "HomeScorers", "AwayScorers",
        "HomeGoalTimes", "AwayGoalTimes",
    ]

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_matches)

    print(f"\nTotal matches generated: {len(all_matches)}")
    print(f"Saved to {output_path}")


if __name__ == "__main__":
    main()
