from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class TableFilterSchema(BaseModel):
    name: Optional[str] = None
    created_at: Optional[str] = None
    city: Optional[str] = None