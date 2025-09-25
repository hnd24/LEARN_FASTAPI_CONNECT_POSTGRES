from pydantic import BaseModel, ConfigDict

class BookBase(BaseModel):
    title: str
    author: str
    description: str
    year: int = 2025

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "The Great Gatsby",
                "author": "F. Scott Fitzgerald",
                "description": "A novel set in the Roaring Twenties.",
                "year": 1925
            }
        }
    }

class BookCreate(BookBase):
    pass

class BookResponse(BookBase):
    id: int

    model_config = ConfigDict(from_attributes=True) 
