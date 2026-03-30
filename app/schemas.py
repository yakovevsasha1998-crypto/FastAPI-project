from pydantic import BaseModel,Field

class User(BaseModel):
    name:str = Field(min_length=2,max_length=20)
    age:int = Field(...,ge=0,le=100)
    description:str = Field(min_length=5,max_length=200)
    
class PutUsers(BaseModel):
    name: str | None = Field(None, min_length=2, max_length=20)
    age: int | None = Field(None, ge=0, le=100)
    description: str | None = Field(None, min_length=5, max_length=200)
    
                     
class DeleteUsers(BaseModel):
    name: str | None = Field(None, min_length=2, max_length=20)
    age: int | None = Field(None, ge=0, le=100)
    description: str | None = Field(None, min_length=5, max_length=200)
    
class PatchUsers(BaseModel):
    name: str | None = None
    age: int | None = None
    description: str | None = None
