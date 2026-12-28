from pydantic import BaseModel ,Field

class TaskCreate(BaseModel):

    title : str= Field(
        min_length = 3,
        max_length = 200
    )

    description : str | None = None 


class TaskResponse(BaseModel):

    id :int
    title: str
    description :str | None
    is_completed : bool

    model_config = {
        "from_attributes" : True
    }


class TaskUpdate(BaseModel):

    title : str | None = Field(
        default = None,
        min_length = 3,
        max_length = 200
    )

    description : str | None = None
    is_completed : bool | None = None