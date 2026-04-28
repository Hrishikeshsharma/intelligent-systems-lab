from fastapi import APIRouter

router = APIRouter(prefix="/api")

@router.get("/")
def root_api():
    return {"message":"Hello World!"}

@router.get("/psgr_one")
def show_det():
    return {
        "name":"Hrishikesh",
        "age":24,
        "city":"Mangaluru",
        "occupation":"Engineer",
        "is_married":False
    }

@router.get("/variable/{value}")
async def dispaly_variable(value):
    return {"entered value":{value}}


