from fastapi import HTTPException
from fastapi import APIRouter
from pydantic import BaseModel
from database import execute_db

router = APIRouter()

class Player(BaseModel):
    name: str
    team: str
    score: int

@router.get("/players")
async def players():
    return execute_db("SELECT * FROM players")

def raise404(who: str):
    raise HTTPException(
            status_code = 404,
            detail = f'{who} not found'
            )

@router.get("/players/{id}")
async def player(id: str):
    id = int(id)
    player = execute_db(f"""
        SELECT name, team_id, score FROM players WHERE id = {id}
                          """)

    if not player:
        raise404('player')

    return player

@router.post("/players/add")
async def add(new_player_data: Player):
    teams = execute_db("""
        SELECT id FROM teams
                          """)

    if new_player_data.team in teams:
        return execute_db(f"""
        INSERT INTO players (name, team_id, score)
        VALUES ('{new_player_data.name}', {new_player_data.team}, {new_player_data.score})
        RETURNING *;
                   """)

    raise404('team')

@router.delete("/player/delete/{id}")
async def delete(id: str):
    id = int(id)
    execute_db(f"""
        DELETE FROM players
        WHERE id = {id}
               """)

