from pydantic import BaseModel
from typing import Optional

class SearchQuery(BaseModel):
    theme_id: Optional[int] = None
    variable_id: Optional[int] = None
    geography_level: Optional[int] = None
    start_year: Optional[int] = None
    end_year: Optional[int] = None