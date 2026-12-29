from pydantic import BaseModel

class TournamentCreate(BaseModel):
    name: str
    rules: str | None
    points_per_win: int = 3
    points_per_tie: int = 1
    points_per_loss: int = 0
