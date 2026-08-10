from database import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, Float, ForeignKey

class TeamsModel(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False)
    relationship("TeamModel")


class PlayerModel(Base):
    id = Column(Integer, primary_key=True, autoincrement=True)
    player_code = Column(String(10), unique=True, nullable=False)
    rating = Column(Float, nullable=False)
    team_id = Column(Integer, ForeignKey())
    

