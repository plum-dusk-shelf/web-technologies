from fastapi import HTTPException
from fastapi import APIRouter
from pydantic import BaseModel
from database import execute_db

teams_db = []

router = APIRouter()

class Team(BaseModel):
    name: str
    city: str
    number_of_players: int
    score: int

@router.get("/teams")
async def teams():
    return execute_db("SELECT * FROM teams")    

def raise404(who: str):
    raise HTTPException(
            status_code = 404,
            detail = f'{who} not found'
            )

@router.get("/teams/{id}")
async def team(id: str):
    id = int(id)
    team = execute_db(f"""
        SELECT name, city, number_of_players, score FROM teams WHERE id = {id}
                          """)

    if not team:
        raise404('team')

    return team


@router.post("/teams/add")
async def add(new_team_data: Team):
    return execute_db(f"""
        INSERT INTO teams(name, city, number_of_players, score)
        VALUES ('{new_team_data.name}', '{new_team_data.city}', {new_team_data.number_of_players}, {new_team_data.score})
        RETURNING *;
            """)


@router.delete("/teams/delete/{id}")
async def delete(id: str):
    id = int(id)
    execute_db(f"""
        DELETE FROM teams
        WHERE id = {id}
               """)

    
