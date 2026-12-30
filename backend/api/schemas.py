from pydantic import BaseModel
from typing import Literal
from datetime import datetime

class TournamentCreate(BaseModel):
    name: str
    rules: str | None
    points_per_win: int = 3
    points_per_tie: int = 1
    points_per_loss: int = 0

    structure: Literal[
        "bracket-single",
        "bracket-double",
        "bracket-consolation",

        "league-round-robin",
        "league-swiss-systems",
        "league-ladder",

        "hybrid-league-to-bracket"
    ] = "bracket-single"

class TournamentOut(BaseModel):
    name: str
    rules: str
    points_per_win: int
    points_per_tie: int
    points_per_loss: int
    created_at: datetime
    structure: str
