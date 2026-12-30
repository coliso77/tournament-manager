from pydantic import BaseModel
from datetime import datetime

class TournamentCreate(BaseModel):
    name: str
    rules: str | None
    points_per_win: int = 3
    points_per_tie: int = 1
    points_per_loss: int = 0

class TournamentOut(BaseModel):
    name: str
    rules: str
    points_per_win: int
    points_per_tie: int
    points_per_loss: int
    created_at: datetime
