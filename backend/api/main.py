from fastapi import FastAPI
from api.schemas import TournamentCreate, TournamentOut
from core.models import Tournament
from datetime import datetime

fastapi_app = FastAPI()

@fastapi_app.get("/api/health")
def health():
    return {"status", "ok"}

@fastapi_app.post("/api/create_tournament", response_model=TournamentOut)
def create_tournament(payload: TournamentCreate):
    tournament = Tournament.objects.create(
        name=payload.name,
        rules=payload.rules,
        points_per_win=payload.points_per_win,
        points_per_tie=payload.points_per_tie,
        points_per_loss=payload.points_per_loss,
        structure=payload.structure,
        created_at=datetime.now()
    )
    return tournament

@fastapi_app.get("/api/tournaments", response_model=list[TournamentOut])
def list_tournaments():
    tournaments = Tournament.objects.all().order_by("-created_at")
    return list(tournaments)