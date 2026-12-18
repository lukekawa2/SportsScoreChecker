Luke Kawa
Sports Score Checker

1. This application can be used by sports fans to check the scores on a given date, the score of their favorite teams in their favorite leagues, and check the box scores of said games to find out how their favorite player is doing. For this app I focused on the big 4 sports and their leagues (NFL, NHL, NBA, MLB)
The /scores route gives all the scores for a given date and user can add parameters to only get scores from a certain league
The /teams route allows for the user to search directly for the score of a specific team. Due to this route connecting with the scoreboard endpoint of the ESPN API. This limits results to games that were played the night before or that day.
The /boxscore route allows users to see the box score of a specific game. The team stats are filtered but the player stats are not filtered.

2. Connection to IS230
Concept 1: API and FastAPI. This application uses FastAPI to create my API in python. Also my API communicates with another API to get the data that the user requests.
Concept 2: The ESPN API and my API communicating demosntrates client/server communication model. My API would be the client which is requesting data (scores, team scores, box scores) from the ESPN API which in this case would be the server.

3.
Python Version- 3.15.2 Virtual Enviornment
Entry Point File: None
Important Files:
FastAPI.py- Is the actual app, and has the end routes to get the desired information
boxscoreStats.py- Dictionary created to help filter the team box score stats for games
requirements.txt- has all the dependencies needed for this program
How to use- explains the best way to use this app
Dependencies and Prerequisites: FastAPI, pydatetime, requests, json, pydantic (BaseModel),boxscoreStats import boxScoreFilter
Installation and Launch: py -m uvicorn FastAPI:app --reload

4. Demonstration walkthroughs
For the best experience while using this program I recommend:

For the /scores route:
If you search from the URL bar you need to include the date
For example: http://127.0.0.1:8000/scores?date=20261101
Notice the format of the data is YYYYMMDD
It is not required but if you know what sport and league you want to search from you can include those as well
When including these type them in lower case
When doing this you should expect to see all the scores of the specified league on that given day or if you don't include a league then all score that ESPN has for that day.

For the /team route:
All three fields are required
When typing in the team name you don't need to include the city where the team is located
For the sport and league again use lower case
If done correctly you should see the most recent score for the specified team, if the team hasn't played the night before or playing on the current day then you will get None returned.

For the /Boxscore route:
The best way to use this route would be to first search the date and league of the game you want to see
This is because you need to use the gameID that is used by ESPN API to search for a specific game

Once you search using the /scores route in the response body of the search you will see the gameID. Copy that ID to your clipboard
After this go to the /boxscore route
When you get to the /boxscore route paste the gameID into the gameID field and again lower case for the sport and league
The box score that you will get is filtered for the teams stats but the player stats are not filtered
If done correctly you should get the boxscore for the game which matches the gameID. In this boxscore the team stats should be filtered to match the boxscoreStats.py filter.

5. Actual Testing
test 1: Testing /scores route
Feature or condition: Should return all scores on a specific day, for a league in specified.
Input:
date:11/01/2026
sport: football
league:nfl
Expected result:
Eagles 10 - Commanders 27
Chiefs 24- Broncos 28
etc etc
Actual Result:
Internal Error 500
Failed
Correction needed is the date must be YYYYMMDD
So this search will give the expected results:
date: 20261101
sport: football
league: nfl

test 2: Testing the /teams route
Feature or condition: Should return the score for a specified team. This is if the team has had a game the day before or on the current day. If not then should return the team and None
Input:
team: pacers
league: nba
sport: basketball
Expected result:
{"search": "pacers",
  "games": [
    {
      "league": "NBA",
      "home_team": "Indiana Pacers",
      "away_team": "Portland Trail Blazers",
      "home_score": "47",
      "away_score": "62"
    }
  ]
}
Actual Result:
{
  "search": "pacers",
  "games": [
    {
      "league": "NBA",
      "home_team": "Indiana Pacers",
      "away_team": "Portland Trail Blazers",
      "home_score": "47",
      "away_score": "62"
    }
  ]
}
Passed

test 3: Testing the /boxscore route
Feature testing to make sure the /boxscore endpoint works and implements the dictionary that is being used as a filter from the boxscoreStats.py file
Input:
sport: football
league: nfl
game_id: 401873026
Expected results:
Should be the box score stats for an NFL football game between the Baltimore Ravens and the Buffalo Bills. And for the team porition of this it should only show netPassingYards, rushingYards, firstDowns, possessionTime, and turnovers. Followed by all player stats
Actual Result:
Box score of the Ravens and Bills game with the correct team stats showing and now additional team stats being returned.
Passed

6.Refinement
Original Issue or Limitation: ESPN API would only return 3 games at a time when I would request scores.
What I changed: I added a collection of leagues at the top of the file. This made it so if the league and sport were left blank that it would return all scores from the specified date. This also meant that when a league and sport was specified that all games from that day would appear.
I checked the change by printing all the games to the log. I would then check these games in the log to a list that I had from google. I would normally use week 8 of the NFL season to check so I would go to the scores of week 8 page on NFL's website

7. Limitations and external dependencies:
Like mentioned the /teams route doesn't give the most recent score of a team unless that team has played the night before or on that day. Also found that if you use this feature while the game is being played then you will get the live score at the time of your search. Another limitation is the readability of the data that is returned for the /boxscore route. I was able to filter the data returned when it came to team stats but ESPN stores the player stats in so many different dictionaries that creating a filter for these would mean creating dictionaries inside of dictionaries to filter them. For example ESPN stores a players passing yards in a Statistics dictionary which then stores a passingStats dictionary and then inside passingStats you can find passingYards.
Dependencies: ESPN API

8. Sources and Assistance
I used this link for the idea of using ESPN API and to see what endroutes that I would want to connect to: https://sportsapis.dev/espn-api
I also used copilot for debugging, Copilot gave me the suggestion of printing out to the log to check things. 




