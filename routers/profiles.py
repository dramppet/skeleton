from fastapi import APIRouter,Response
from services import profiles_services

profiles_router = APIRouter(prefix='/profiles',tags=['Profiles'])

@profiles_router.get('/')
def get_profiles(country_code: str | None = None):
    return profiles_services.get_all(country_code)

@profiles_router.get('/{id}')
def get_profile_by_id(id: int):
    profile = profiles_services.get_by_id(id)
    return profile or Response(status_code=404)