from pydantic import BaseModel,StringConstraints
from typing import Annotated

class Profile(BaseModel):
    id: int | None = None
    ip_address: Annotated[str,StringConstraints(min_length=8)]
    country_cod: Annotated[str,StringConstraints(min_length= 2)]
    
    @classmethod
    def from_query_result(cls,id,ip_address,country_cod):
        return cls(
            id = id,
            ip_address = ip_address,
            country_cod = country_cod
        )