from pydantic import BaseModel
from typing import List, Optional

class Developer(BaseModel):
    name:str
    experience: Optional[int]=None

