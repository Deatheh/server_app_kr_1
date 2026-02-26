from pydantic import BaseModel, ValidationError, field_validator

class User(BaseModel):
    name: str
    id: int

class User2(BaseModel):
    name: str
    age: int

class Feedback(BaseModel):
    name: str
    message: str

    @field_validator('name')
    def check_name(cls, value):
        if len(value) < 2:
            raise ValueError('String should have at least 2 characters')
        elif len(value) > 50:
            raise ValueError('String should have at most 50 characters')
        return value

    @field_validator('message')
    def check_message(cls, value):
        if len(value) < 10:
            raise ValueError('String should have at least 10 characters')
        elif len(value) > 500:
            raise ValueError('String should have at most 500 characters')
        ban_word = ["кринж", "кринжа", "кринжу", "кринжом", "кринже", "рофл", "рофла", "рофлу", "рофлом", "рофле", "вайб", "вайба", "вайбу", "вайбом", "вайбе"]
        for word in ban_word:
            if word in value.lower():
                raise ValueError('String should not contain ban-words')
        return value