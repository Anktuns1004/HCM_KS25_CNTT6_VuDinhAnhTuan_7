from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from models import PlayerModel
from database import engine, Base, get_db
from schemas.schema import PlayerCreate,PlayerResponse
app = FastAPI()

Base.metadata.create_all(bind = engine)
@app.get("/players")
def get_all(db: Session = Depends(get_db)):
    return db.query(PlayerModel).all()

@app.get("/players/{player_id}")
def get_id(id: int, db:Session = Depends(get_db)):
    return db.query(PlayerModel).filter(PlayerModel.id == id).first()

@app.post("/players/{player_id}")
def create_player(players:PlayerCreate, db: Session):
    return {
        "statusCode": 201,
        "message": "Tao thanh cong",
        "data": create_player
    }
       
    
