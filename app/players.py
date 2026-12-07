
from fastapi import HTTPException, APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models import Player, Team


router = APIRouter()


class PlayerCreate(BaseModel):
    name: str
    team: int
    score: int


@router.get("/players")
async def players(db: Session = Depends(get_db)):
    return db.scalars(select(Player)).all()


def raise404(who: str):
    raise HTTPException(
        status_code=404,
        detail=f"{who} not found"
    )


@router.get("/players/{id}")
async def player(id: int, db: Session = Depends(get_db)):
    player = db.get(Player, id)

    if player is None:
        raise404("player")

    return {
        "name": player.name,
        "team_id": player.team_id,
        "score": player.score
    }


@router.post("/players/add")
async def add(
    new_player_data: PlayerCreate,
    db: Session = Depends(get_db)
):
    team = db.get(Team, new_player_data.team)

    if team is None:
        raise404("team")

    new_player = Player(
        name=new_player_data.name,
        team_id=new_player_data.team,
        score=new_player_data.score
    )

    db.add(new_player)
    db.commit()
    db.refresh(new_player)

    return new_player


@router.delete("/player/delete/{id}")
async def delete(id: int, db: Session = Depends(get_db)):
    player = db.get(Player, id)

    if player is None:
        raise404("player")

    db.delete(player)
    db.commit()

    return {"message": "Player deleted"}

