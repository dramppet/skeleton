from pydantic import BaseModel,StringConstraints,Field
from typing import Annotated

class Profile(BaseModel):
    id: int | None = None
    ip_address: Annotated[str,StringConstraints(min_length=8)]
    country_code: Annotated[str,StringConstraints(min_length= 2)]
    
    @classmethod
    def from_query_result(cls,id,ip_address,country_code):
        return cls(
            id = id,
            ip_address = ip_address,
            country_code = country_code
        )
        
class Category(BaseModel):
    id: int | None = None
    name: Annotated[str,StringConstraints(min_length=3)]
    
    @classmethod
    def from_query_result(cls,id,name):
        return cls(
            id = id,
            name = name
        )

class Product(BaseModel):
    id: int | None = None
    name: Annotated[str,StringConstraints(min_length=2)]
    price: Annotated[float,Field(gt = 0)]
    category_id: int
    
    @classmethod
    def from_query_result(cls,id,name,price,category_id):
        return cls(
            id = id,
            name = name,
            price = price,
            category_id = category_id
        )
        
class Interest(BaseModel):
    profile_id: int
    category_id: int
    relevance: int
    
    @classmethod
    def from_query_result(cls,profile_id,category_id,relevance):
        return cls (
            profile_id = profile_id,
            category_id = category_id,
            relevance = relevance
        )
        
class FavouriteCategory(BaseModel):
    id: int
    name: str
    relevance: int

    @classmethod
    def from_query_result(cls, id, name, relevance):
        return cls(id=id, name=name, relevance=relevance)
        
class ProfileDetails(Profile):
    favourite_categories: list[FavouriteCategory] = []