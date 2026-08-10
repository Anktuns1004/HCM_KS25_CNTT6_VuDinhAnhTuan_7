from database import Base
from pydantic import BaseModel
from typing import Optional


class PlayerCreate(Base):
    id: int
    name: str

class PlayerResponse(Base):
    
    
