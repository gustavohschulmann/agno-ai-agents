from pydantic import BaseModel

class Body(BaseModel):
    message: str

class ResponseModel(BaseModel):
    response: str