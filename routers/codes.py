from fastapi import APIRouter
from services import profiles_services

codes_router = APIRouter(tags=['All country cod'])


@codes_router.get('/country-codes')
def get_country_codes():
    return profiles_services.get_country_codes()
