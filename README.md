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
