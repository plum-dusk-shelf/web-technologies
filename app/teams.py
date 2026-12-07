
from fastapi import HTTPException, APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models import Team


router = APIRouter()


class TeamCreate(BaseModel):
    name: str
    city: str
    number_of_players: int
    score: int


@router.get("/teams")
async def teams(db: Session = Depends(get_db)):
    return db.scalars(select(Team)).all()


def raise404(who: str):
    raise HTTPException(
        status_code=404,
        detail=f"{who} not found"
    )


@router.get("/teams/{id}")
async def team(id: int, db: Session = Depends(get_db)):
    team = db.get(Team, id)

    if team is None:
        raise404("team")

    return {
        "name": team.name,
        "city": team.city,
        "number_of_players": team.number_of_players,
        "score": team.score
    }


@router.post("/teams/add")
async def add(
    new_team_data: TeamCreate,
    db: Session = Depends(get_db)
):
    new_team = Team(
        name=new_team_data.name,
        city=new_team_data.city,
        number_of_players=new_team_data.number_of_players,
        score=new_team_data.score
    )

    db.add(new_team)
    db.commit()
    db.refresh(new_team)

    return new_team


@router.delete("/teams/delete/{id}")
async def delete(id: int, db: Session = Depends(get_db)):
    team = db.get(Team, id)

    if team is None:
        raise404("team")

    db.delete(team)
    db.commit()

    return {"message": "Team deleted"}

