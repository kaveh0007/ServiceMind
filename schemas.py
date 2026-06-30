from pydantic import BaseModel, Field
from typing import Annotated, Optional
from datetime import datetime, UTC
from functools import partial

class UserQuery(BaseModel):
    user_id: int
    case_id: int
    query: Annotated[str, Field(min_length=5)]
    query_time: Annotated[Optional[datetime], Field(default_factory=partial(datetime.now, tz=UTC))]