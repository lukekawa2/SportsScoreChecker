from fastapi import FastAPI
from pydantic import BaseModel
import requests
import json
from _pydatetime import datetime, timedelta
from dotenv import load_dotenv
from boxscoreStats import boxScoreFilter

app = FastAPI()
Leagues = [
    ("football", "nfl"),
    ("basketball", "nba"),
    ("baseball", "mlb"),
    ("hockey", "nhl")
]

def get_boxscore_filters(league):
    return boxScoreFilter.get(league)

def filter_team_stats(team_data, league):
    filters = get_boxscore_filters(league.upper())
    if not filters:
        return team_data
    wanted_stats = filters["team"]
    filtered_stats = []

    for team in team_data:
        team["statistics"] = [
            stat
            for stat in team["statistics"]
            if stat["name"] in wanted_stats
        ]
        filtered_stats.append(team)

    return filtered_stats

@app.get("/")
def home():
    return {"Welcome to my Sports Checker App!"}

@app.get("/scores")
def scores(
            date: str,
            sport: str = None,
            league: str = None
):

            games = []
            if sport and league:
                leagues_to_search = [(sport, league)]
            else:
                leagues_to_search = Leagues
            for current_sport, current_league in leagues_to_search:

                    url = (
                        f"https://site.api.espn.com/apis/site/v2/"
        f"sports/{current_sport}/{current_league}/scoreboard"
              f"?dates={date}"
                    )
                    print(date)
                    print(url)
                    response = requests.get(
                        url,
                        timeout = 10
                    )
                    response.raise_for_status()
                    data = response.json()
                    print("League:", current_league)
                    print("Events:", len(data.get("events", [])))
                    print("# of events", len(data.get("events",[])))

                    for event in data.get("events", []):
                        competitions = event.get("competitions", [])
                        if not competitions:
                            continue

                        competition = event["competitions"][0]
                        competitors = competition.get("competitors", [])

                        home_team = None
                        away_team = None
                        home_score = None
                        away_score = None

                        for team in competitors:
                            if team["homeAway"] == "home":
                                home_team = team["team"]["displayName"]
                                home_score = team["score"]

                            if team["homeAway"] == "away":
                                away_team = team["team"]["displayName"]
                                away_score = team["score"]

                        print("Adding:", home_team, "vs", away_team, current_league)
                        games.append({
                            "game_id" : event.get("id"),
                            "home_team": home_team,
                            "away_team": away_team,
                            "home_score": home_score,
                            "away_score": away_score,
                            "league": current_league.upper()
                        })
            return {
                        "date": date,
                        "sport": sport,
                        "league": league,
                        "games": games,
                        "data_source": "ESPN"
                    }
@app.get("/team")
def team_lookup(
        team : str = None,
        league : str = None,
        sport : str = None,
):
    url = (
        f"https://site.api.espn.com/apis/site/v2/"
        f"sports/{sport}/{league}/scoreboard"
    )
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    team_search = []
    for event in data.get("events", []):
        games = event.get("competitions", [])
        if not games:
            continue

        games = event["competitions"][0]
        teams = games.get("competitors", [])

        home_team = None
        away_team = None
        home_score = None
        away_score = None

        for team_data in teams:
            if team_data["homeAway"] == "home":
                home_team = team_data["team"]["displayName"]
                home_score = team_data.get("score")

            if team_data["homeAway"] == "away":
                away_team = team_data["team"]["displayName"]
                away_score = team_data.get("score")
        if(team.lower() in (home_team).lower() or team.lower() in (away_team).lower()):
            team_search.append({
                "league": league.upper(),
                "home_team": home_team,
                "away_team": away_team,
                "home_score": home_score,
                "away_score": away_score,
            })
    return{
        "search": team,
        "games" : team_search
}

@app.get("/boxscore")
def boxscore(
        sport: str = None,
        league: str = None,
        game_id: str = None
):
    url = (f"https://site.api.espn.com/apis/site/v2/"
           f"sports/{sport}/{league}/summary?event={game_id}"
           )
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    game = data.get("boxscore", [])
    filtered_teams = filter_team_stats(
        game.get("teams", []),
        league
    )
    print(json.dumps(game, indent=2))

    filters = get_boxscore_filters(league)
    print(filters)

    return{
        "game_id":game_id,
        league: league.upper(),
        "teams": filtered_teams,
        "players": game.get("players", [])
    }







