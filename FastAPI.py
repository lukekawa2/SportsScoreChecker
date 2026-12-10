from fastapi import FastAPI
from pydantic import BaseModel
import requests
import json
from _pydatetime import datetime, timedelta
from dotenv import load_dotenv

app = FastAPI()
API_KEY = "123"
@app.get("/")
def home():
    return {"Welcome to my Sports Checker App!"}

@app.get("/scores")
def scores( date:str, league: str = None):
    params =  {
            "d": date
            }
    response =requests.get(
        "https://www.thesportsdb.com/api/v1/json/123/eventsday.php",
        params = params,
        timeout = 10
    )

    response.raise_for_status()
    data = response.json()



    games = []

    if data.get("events"):
        for game in data["events"]:

            print(game.get("strLeague"))

            if league and game.get("strLeague", "").upper()!= league.upper():
                    continue

            games.append({
                "home_team": game.get("strHomeTeam"),
                "away_team": game.get("strAwayTeam"),
                "home_score": game.get("intHomeScore"),
                "away_score": game.get("intAwayScore"),
                "league": game.get("strLeague")

            })
    return {
                "date": date,
                "games": games,
                "data_source": "TheSportsDB"
            }




